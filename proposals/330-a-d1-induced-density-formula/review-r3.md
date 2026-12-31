I have no Write tool in this session (tools available: Read, Grep, Glob, Bash, WebFetch), and my operating instructions prohibit creating report files, so I return the full review inline below for the orchestrator to persist as `review-r3.md`.

---

VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

# Gatekeeper review — proposal 330-a-d1-induced-density-formula, round 3 (revision round)

**Base:** `2de51a3` (HEAD, branch `local/gpu`). **Reviewer:** independent gatekeeper, read-only.

**Files hash-verified before reviewing (all four exact matches):**
`proposal-r3.md` 75,893 B sha256 `da094c35…c797b`; `review-r2.md` 44,601 B sha256 `424231ab…dfc8c`; `proposal-r2.md` 49,920 B sha256 `aa230815…e8ca6`; `verify_330_r3.py` 44,232 B sha256 `b681dc6c…ed2fb`.

---

## Verdict

Every r1 finding and the RESEARCHER-DECISION stay CLOSED on evidence I re-derived myself, all three round-2 informational findings are genuinely applied as records with the mathematics unchanged, and my own independent re-derivation (different `θ₀`, different profiles, exact symbolic algebra) reproduces every central equation — the single new item is a one-character hash transcription typo that I record as informational and correct here, so the package merits a bare ACCEPT.

---

## Source reading

**Digest + targeted reads.** No full scan performed and none claimed.

- `python scripts/make_digest.py --check` prints `DIGEST CURRENT` (re-run by me); head `2de51a3`, `dirty-chapters: no`, `files: 30`.
- `chapters/` and `bib/` are **clean at `2de51a3`** (`git status --short -- chapters/ bib/ namcg-book7.tex` empty). The tree is dirty only in `reports/ledger.md` and `reports/graph/frontier.yaml` (orchestrator bookkeeping, already dirty at session start) and in `proposals/`. **No 330 record has been written to the ledger** — the only two `330` hits in the ledger diff are the 329 record's own "next proposal ID 330" counter lines (LF L10244-10245). No untracked file exists outside `proposals/`.
- Live reads performed in full this round: `review-r2.md` in full; `proposal-r2.md` and `proposal-r3.md` in full plus the `diff -u` (18 hunks, 540 added / 256 removed lines) used to scope the changed-claim sweep; appH L15-17, L126-133, L2243, L2339, L2424, L2531, L2576, L2579, L2650-2651, L2905-2912, L3565-3571, L3582-3586, L3593-3597, L3653-3659, L3663, L3671, L3694-3702, L10038-10043; ch17 L688-693, L705, L718-755; ledger LF L10101-10153 plus a re-run STALLED scan; frontier LF L176-192; 328 `proposal-r3.md` L685-703; 327 `proposal-r4.md` L374, L385, L389, L536-565; `scratch/gk330/gk_gk11c.py`.
- **No unreadable files.**

### LF-citation convention (applied throughout)

Re-measured by me: appH is CRLF with **0 bare LF** (1,820,239 B, 10,981 CR, 10,981 CRLF, `b"\n"`-split yields 10,982 elements, last empty), so LF line = CRLF line = index in a `b"\n"` split + 1. `reports/ledger.md` carries exactly **4 bare CR bytes** (1,588,197 B, 10,245 LF terminators); I cite ledger LF lines and never `splitlines()`. 328/327 proposal files are pure LF (0 CR). All citations below are LF-verified against live bytes.

---

## Claim under review

**Problem A** (`ass:dictionary`, the matrix-to-modular map), route (b) sub-problem 1, the (D-1)/(D-2) density distinction.

Quoted verbatim from the problem-ledger appendix, appH L15-17 (live, re-read this round):

> `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.`
> `Completion: PROGRAMME CONDITIONAL.`

*Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.*

**Original target**, ch17 L721-723 (`sec:ch17-done` item 1), live and verbatim:

> "Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item."

**Critical-path set re-derived from live ch17 L720-752 by my own read:** A (L721), B (L724), C (L728), D1 (L732), E (L738), F (L740), G-derived (L743), N (L747). H, I, J optional (ch17 L705, verbatim: "Problems~H, I, and J are optional within their stated scopes."). The proposal's re-derivation is **correct line by line**. ch17 L688-693 verified verbatim: a derivation of B or F that still invokes `ass:dictionary` is DERIVED only after Problem A. appH L10040-10042 verified: the matrix-derived route through `ass:Sent-density` depends on Problem A.

**Edge attacked:** 328 avenue 1, frontier `next_A1_lead` (frontier L179, `rank: 2`, `edge: "NONE MINTED - named lead, not an edge id"`, src quoting 328 `review-r3.md` L100). Verified. Frontier L186 records "Next free ledger ordinal 234; next proposal ID 330"; L190 `next_full_scan_ordinals_post328_329slug: [234]`. Verified.

**Proposal headline (r3):** unchanged mathematics from r2 — the two "induced densities" are the induced densities of the two faces of one recorded relabelling flow `T_ε(y) = y + ε θ₀ b(y)`; under reading (S) (an **input**) the graph-restriction density has first-order coefficient exactly 0, versus (D-2)'s `±½θ₀F`; the 327 symmetry clause is branch-conditional. Round 3 amends wording (N1), re-scopes one support citation (N2), carries one caveat explicitly (N3), records one corrected condition (GK-11) and strengthens verification (C6, ST10, pins P31-P45). No closure claimed.

---

## Checks performed

### 1. Reproduction pack (run first, per protocol)

- `python -I verify_330_r3.py` → **`--- summary: 72 checks, 0 failures ---`, exit 0** (my own run).
- `python -I verify_330_r3.py --selftest` → **all ten ST1-ST10 `[FIRED]`, `0 missed perturbations`, `ALL PERTURBATIONS FIRED`, exit 0**.
- **Both of my live runs are byte-identical to the captured outputs** (compared after EOL normalisation: 5,066 and 5,897 normalised bytes respectively).
- Captured-output metadata: `output_verify_330_r3.txt` 5,140 B, sha256(16) `5ce24e076c62f3c9` — **matches**. `output_selftest_330_r3.txt` 5,986 B — byte count matches, but the sha256(16) **stated in the proposal is malformed** (17 hex characters); see finding I1.
- **r2 baseline re-run by me:** `verify_330_r2.py` → 56 checks / 0 failures, exit 0, and `--selftest` all nine fired. So "56 inherited + 16 new = 72" is arithmetically confirmed, and the 16 new checks are exactly 9 pins (P31-P39) + 6 baseline hashes (P40-P45) + C6, as the proposal states.
- **Baseline pins P40-P45 re-check on every run** (I confirmed they are inside `block_P`, which runs unconditionally): all six r1/r2 baselines sha256-identical.

### 2. Independent re-derivation (my own scripts, run from a temporary directory outside the repository)

I re-derive every central equation independently of the researcher's pack — different `θ₀`, different control profiles, exact symbolic algebra rather than finite differences where the pack used numerics.

- **GK-A (flow duality).** `(T_ε(y))_2 = σ²(y)` identically for a nontrivial antisymmetric `θ₀`, non-polynomial `A` and `G = sin(y₁)y₄`; hence `T_ε^{-1}(Π) = {σ² = 0}` = the dressed slice. **Confirmed.**
- **GK-B (slice height).** Substituting the 2-term height into the slice equation leaves residual `O(ε³)`; against an exact Newton solve of `y₂ + ε ζ₂ = 0`, the 1-term error scales as `ε²` (successive ratios 3.92 / 3.85 / 3.72 under ε-doubling) and the 2-term error as `ε³` (ratios 7.84 / 7.70 / 7.44, and `≤ 10·ε³` at every sample). **Confirmed** — this independently reproduces the pack's `S3` ratios `[7.85, 7.92, 7.96]`.
- **GK-C (Result A).** `w = √(1+|∇η|²)` with `η = −ε ζ₂|_Π` expands to `1 + 0·ε + ½|∇_base ζ₂|²|_Π · ε² + O(ε³)`: the `ε⁰` and `ε¹` coefficients are **exactly** 0 and the `ε²` coefficient is **exactly** `½|∇(θ₀b)₂|²|_Π`. The matrix-determinant lemma is re-checked at `n = 5` (independent of the pack's `n = 3`). **Confirmed.**
- **GK-F ((D-2) identity).** `div(θ₀b) − ½θ₀^{ij}F_{ij} = 0` for a general constant antisymmetric `θ₀` and `b = A − ∂G`, `F = dA`; the identity **fails** for a symmetric `θ₀` (antisymmetry is load-bearing); `div(θ₀ ∂λ) = 0` for four structurally different `λ` (`y₁y₃`, `y₂`, `y₁²+y₃y₄`, `e^{y₂}y₄`). **Confirmed.**
- **GK-E.** `det(I + εM) = 1 + ε tr M + O(ε²)`. **Confirmed.**
- **Block C, independently rebuilt.** With `θ₀ = (a01, a02, a03, a12, a13, a23) = (3/2, −1/4, 7/10, −2/5, 1/3, 4/5)` and **profiles different from the pack's** — `A = (5y₂, 0, 0, 0)` and `χ = y₁y₄ + y₃²` — I get `c₁ = 0`, `c₂ = −5θ₀^{(0,1)}` (isolating (D-2)), and `c₂ = 0` with `c₁ = ½(θ₀^{(1,3)²} + 4θ₀^{(1,2)²} + θ₀^{(1,0)²}) = 2701/1800` (isolating (D-1)). On the pack's own `χ = y₁y₃` my code reproduces `c₁ = ½(θ₀^{(1,0)²} + θ₀^{(1,2)²}) = 241/200`. **The separation is structural, not an artifact of the pack's chosen `θ₀`.**
- **Orbit covariance, independently.** `c₂` is invariant under **five** orbit shifts (two generic, three special); `c₁` **moves** under two generic shifts and is **fixed** under three special ones (`λ = y₂`, `y₂³`, `5y₂`); `c₂` is independent of `G` for three different `G`. This is the precise content of the N1 "generally orbit-dependent / non-invariance" claim, and it holds.
- **327 model, exact symbolic (n = 4, rational entries).** `d(M^T C M)/dε|₀ = C₁ + W^T C₀ + C₀W` for both `W = 0` and a generic non-symmetric `W`; the dressing gives `C₁ + [C₀,Ξ]`; the corpus identity at appH L2909-2912 (no density term) is reproduced; `W = 0` kills the density term identically; `√(1+εx) = 1 + (ε/2)x + O(ε²)` giving `W = ¼θ₀F` on the (D-2) branch; and `{(¼θ₀F)I, C₀} ≠ 0`, so the branches are distinguishable. **All confirmed** (this also confirms the anticommutator `{W,C₀}` form the proposal states in Part 5).
- **GK-11, re-tested by me (gatekeeper side; the researcher was correctly instructed not to).** For a general constant ambient metric the `ε¹` coefficient of `det(pullback)` is **not** identically zero. **The minimal block-diagonal set `{g₀₁, g₁₂, g₁₃} = 0` does make it vanish** (verified symbolically, and with those entries kept symbolic in a nontrivial base block); the r2 test's superset `{g₀₁,g₀₂,g₀₃,g₁₂,g₁₃}` also vanishes; zeroing only `{g₀₁,g₀₂,g₀₃}` leaves it nonzero; and for the flat metric `ε¹ = 0` with `ε² = |∂₁z|² + |∂₃z|² + |∂₄z|²`, an **independent confirmation of Result A**. Details under flag 3 below.

### 3. Corpus and citation verification (all against live bytes, LF convention)

**Every citation in the changed text was checked. All verified verbatim:**

- appH L15-17 Problem A label (exact three-field wording) — reproduced exactly, unchanged.
- appH L2243 `Fix a positive-definite form \(h_{\mu\nu}\) on the index set, such as \(\delta_{\mu\nu}\) of the Euclidean section` — the **selection form on the matrix index set**. **N2 re-scoping accurate.**
- appH L2576 `Keep the notation of the preceding paragraph on the Euclidean section, where \(w=\delta\)` — present verbatim; **N2's re-characterisation as the Gaussian-operator weight is correct**: L2531 reads "It replaces the Gaussian operator \(L\otimes1\), \(L=\sum_lw_l(\mathrm{ad}^x_l)^2\)", L2339 is headed "Weights of the quadratic operator", and L2424 / L2579 both state `h = √ξ w`. **The relation the proposal invokes is in the corpus at both cited lines.**
- appH L126-133 trace pairing with the "trace density" at L131; L3671 "flat density"; L2905 symplectic form (no density); L2908 symmetric-map caveat; L2909-2912 covariance identity. **All verified.**
- appH L3565 `b = A − ∂G`; L3568-3571 slice as zero set of `J'_2 = σ²`, graph of first-order height `−ε(θ₀b)₂`, IFT nondegeneracy; L3582-3586 the boundary transport with `R_ε = {y : y + εθ₀b(y) ∈ R}` and the minus sign; **L3593-3597 the (D-1) record with no formula**; L3653-3659 the (D-2) record with `div(θ₀b) = ½θ₀F`, `F = dA` at L3657; L3663 "graph restriction"; L3671 "flat density". **All verified.**
- **I re-derived the F3 sign chain myself:** with `R_ε = T_ε^{-1}(R)`, `∫_{R_ε} φ̄ψ dy = ∫_R (φ̄ψ)∘T_ε^{-1} · det(DT_ε^{-1}) dx`, whose `ε`-derivative is `∫_R [−(θ₀b·∂)(φ̄ψ) + (φ̄ψ)div(θ₀b)] = −∫_R div((φ̄ψ)θ₀b) = −∫_{∂R}(θ₀b·n)φ̄ψ dσ` — exactly appH L3585. The corpus minus sign **does** coincide with the pullback convention, and the pullback density `det(DT_ε)^{-1} = 1 − ε·½θ₀F + O(ε²)`. The proposal's "established up to the sign convention the corpus records" is not merely honest but correct.
- **P19 ((L-1) absence) re-scanned by me independently:** no `sqrt` / `det` / `induced density is` / `equals the graph` token in appH L3557-3700; the region's single `det` occurrence is inside the word "determined" at L3658. **(L-1) stands.**
- **DRAFT anchor re-measured by me:** the block appH L3694-L3702 is **432 bytes, sha256(16) `3fcf1239a6d3089f`, 1 occurrence**; the bare `\paragraph{Missing step.}` occurs **9×**, so it is not a valid anchor alone. **Confirmed.**
- ledger LF L10110 `symmetry clause follows without additionally supplying (L-1) density-acts-as-multiplication or` and LF L10111 `(L-2) a real graph basis` — **328's (L-1)/(L-2) labels confirmed**, so the proposal's label-collision note (328's (L-1) distinct from this package's; (L-2) shared) is **accurate**. LF L10126-10127 "a LEAD for future work, not a result"; L10141; L10145-10147. **Verified.**
- **STALLED scan re-run by me:** the only STALLED records at ledger LF ≥ 9700 are **307 at L9784** and **322 at L9946** — the carried claim is correct.
- frontier LF L176 (the `ass:Sent-density` gate quote), L179, L186, L190. **Verified.**
- 327 `proposal-r4.md` L374 (row 6, model), L385 (row 17, unresolved — the named missing step), L389 (row 21), and the hypothesis block L544-557 read in full. **The conflation is real:** L551-552 names "the same relabelling Jacobian density" (the (D-2) wording, closed by the `(H3)` label at L553) while L555-557 calls `W` "the symmetric induced density of the graph restriction" (the (D-1) wording).
- 328 `proposal-r3.md` L690-692 (height increment), L693-699 (`W` is (D-2), conditioned on the absent basis/multiplication link), L701-703 ("the multiplication/basis link is absent"). **All verified verbatim.**
- Both SME scout reports exist and contain **0** hits for induced-density / relabelling / graph-restriction tokens (re-grepped by me). The carried claim stays accurate.

### 4. Shared tooling

- `python scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`, exit 0.
- `python scripts/label_index.py` → exit 0. Labels used by the DRAFT and the proposal all resolve: `ass:dictionary` (ch03), `sec:ch17-done` (ch17), `def:rhoD` (ch06). **0 duplicate labels** across `chapters/`.
- `scripts/citecheck.py` **not applicable**: no manuscript, `bib/` or BibTeX change this round (`bib/` clean at HEAD).

### 5. Right-margin / build

**Not applicable and not required:** no payload is spliced, no `chapters/` file is touched, and the DRAFT is carried byte-identical to r2 (I diffed the two ` ```latex ` blocks: **identical**). No compile certificate or `build_check` run applies. The DRAFT's LaTeX is brace- and paren-balanced, uses one defined label, and contains no process language. The proposal's forward-looking right-margin caution is recorded and I concur that a build scan is required at any future integration.

---

## Adjudication of the three researcher flags

### Flag 1 — verdict-vs-severity framing. **The researcher's reading is correct; my r2 verdict line was over-strong. The package merits a bare ACCEPT.**

`review-r2.md` states, in its own words: "No blocking and no major findings. Three informational points, none of which blocks acceptance"; N1 "Required action. **None required for acceptance**"; N2 "Required action. **None required**"; N3 "Required action. **None required for acceptance**"; and the disposition "**Accept the package as recorded**; do not integrate this round". A verdict line of `ACCEPT WITH REQUIRED REVISIONS` carrying `OPEN: 0/0` with no required action anywhere in the review is internally inconsistent: per the standing definitions, `ACCEPT WITH REQUIRED REVISIONS` means "specified corrections **necessary** before acceptance", and none were specified. I correct that here, in the same spirit as the two self-corrections my r2 review already made.

The framing in `proposal-r3.md`'s header is therefore **acceptable and honest**: it quotes the review's own severity labels rather than paraphrasing them, it does not use the framing to dodge anything (the researcher applied all three items *and* the GK-11 correction, and added 16 verification checks), and it correctly states that no mathematics changed. Nothing in r3 overclaims in order to cash the framing.

**Consequently the package merits a bare ACCEPT**, on the substance: the central mathematics is valid and independently re-derived; the assumptions are explicit (reading (S) is classified `input`, not smuggled in as a derivation); the wording does not overstate scope (no closure, branch-conditional in both directions, sign carried as a convention, N1 qualifier applied at every predicate site, N3 caveat carried beside the (D-2) branch); and the anchor and LaTeX are verified.

### Flag 2 — GK-J intermediate expression. **The researcher is right; my r2 text has a slip. Conclusion unaffected.**

I recomputed it. Under the pack's convention (0-based indices, `Π = {y₂ = 0}`, index 1 slice-normal) with profile 1 `A = (y₂,0,0,0)` and the ST8/C6 special shift `λ = y₂`:

```
d lambda       = [0, 1, 0, 0]
b' = A - dlamb = [y2, -1, 0, 0]
(theta0 b')_1  = -1.0*y2          (= theta0[1][0]*y2, since theta0[1][1] = 0)
review-r2 claimed theta0[1][0]*(y2-1) = 1.0 - 1.0*y2
difference     = -1.0              (a constant)
base gradient of (theta0 b')_1 = [0, 0, 0]  ->  c1 = 0
```

The shifted `-1` lands in component 1, where `θ₀^{(1,1)} = 0` by antisymmetry, so the correct expression is `θ₀^{(1,0)} y₂`, not `θ₀^{(1,0)}(y₂ − 1)`. `review-r2.md` L243 is wrong in that intermediate expression; the researcher's correction is exact, including the "differing by the constant −1" characterisation. **The conclusion is unaffected** — the base gradient vanishes either way, so `c₁` stays 0, ST8 fires, and C6's special half holds. `PRIOR-CLAIM-ERROR` is **not** flagged: the rule targets a previously merged/accepted *manuscript* claim, and `review-r2.md` is a review document never merged into the manuscript. Recorded as a correction to my own review.

### Flag 3 — GK-11 zeroing set. **The researcher's reading is correct, and I have now closed the minimality question myself.**

Reading `scratch/gk330/gk_gk11c.py`, the block-diagonal test zeroes `{g01, g02, g03, g12, g13}` — which does include the two **base-base** components `g02`, `g03` in addition to the three normal-base cross-components. The researcher's handling is the honest one: record the **verbal** form, do not claim minimality, and flag it so any ledger record carries the verbal form rather than the zeroing set. The dispatch correctly forbade re-derivation on the researcher's side.

I closed the gap myself (gatekeeper re-derivation, permitted): **the minimal cross-component set `{g₀₁, g₁₂, g₁₃} = 0` alone does make the `ε¹` coefficient vanish**, verified symbolically and with those entries kept symbolic inside a nontrivial base block. So the verbal form recorded in Part 3 — "block-diagonal in the slice/normal split, definitionally, when the components crossing the slice-normal direction and the base directions vanish" — is **correct and complete**, and the r2 test's superset was over-zealous rather than the verbal claim being loose. The researcher's observation stands as an accurate note about the *test*, and the record is strengthened, not weakened. Any ledger record should carry the verbal form, as the researcher says.

---

## Findings

### Per-finding re-verification (r1 F1-F9, the RESEARCHER-DECISION, and r2 N1-N3)

| Item | r2 status | r3 re-verification | Evidence |
|---|---|---|---|
| **F1** claim 11 split (11a established / 11b conditional) | CLOSED | **CLOSED** | Rows 11a/11b untouched in r3; my recount of the table gives 11a in `established` and 11b in `conditional`. Result C's face-identification sentence unchanged apart from the N1 qualifier. The split's dependency lists are genuinely non-conditional. |
| **F2** branch-conditional vacuity; no "mistake" framing | CLOSED | **CLOSED** | r3 **strengthens** the branch caveat (N3 added beside the (D-2) branch) without selecting a branch; M4's comment carries the N3 note and stays branch-neutral; ST6-ST9 kept and firing. |
| **F3** (D-2) sign: corpus transport realises the minus sign | CLOSED | **CLOSED** | I re-derived the sign chain myself (§2/§3 above): the boundary term is exactly `−∫_{∂R}(θ₀b·n)φ̄ψ` and coincides with the pullback convention. Pins P20/P21 reproduce. |
| **F4** reading (S) re-anchored on L126-133 / L3671 / L2905 | CLOSED | **CLOSED** | r3 **extends** the re-scoping (N2); the three load-bearing anchors are unchanged and re-pinned (P11/P12/P15/P22-P25), all verified verbatim. |
| **F5** constructive block C; teeth ST6-ST9 | CLOSED | **CLOSED** | C1-C5/D5 untouched and reproducing; I rebuilt block C independently with a different `θ₀` and different profiles and the separation is structural. r3 adds C6 and ST10. |
| **F6** line counts 10,981 CRLF / 10,982 split elements | CLOSED | **CLOSED** | Re-measured by me: 1,820,239 B, 10,981 CR, 10,981 CRLF, 0 bare LF, 10,982 split elements. Pin L3 reproduces. |
| **F7** increment over 328 scoped | CLOSED | **CLOSED** | 328 L690-692 verified verbatim; the N1 qualifier is consistent with the scoping. |
| **F8** symmetric-map caveat (appH L2908) | CLOSED | **CLOSED** | L2908 and L2909-2912 verified verbatim; P26/P27 reproduce; the Part 5 branch caveat is intact. |
| **F9** DRAFT grammar + right-margin caution | CLOSED | **CLOSED** | The DRAFT is **byte-identical** to r2 (diffed); brace/paren-balanced; one defined label; no process language. Anchor re-measured at 432 B / `3fcf1239a6d3089f` / 1 occurrence; `\paragraph{Missing step.}` 9×. |
| **RESEARCHER-DECISION** which branch to foreground | CLOSED (option (b)) | **CLOSED** | Unchanged; N3 is carried beside the branch question exactly as the r2 review recommended ("Carry Finding N3's caveat with it"). Correct routing under the standing rules: a scope-of-record choice touching no label, no Chapter 17 scope, no critical-path set, no core assumption and no merged text. |
| **N1** "generally" qualifier | informational | **CLOSED** | All six cited locations verified as r2 line numbers carrying the unqualified form (r2 L46, L73, L303, L304, L313, L379), and r3 carries "generally" at every corresponding predicate site (r3 L70, L99, L403, L404, L413-414, L493). The claim is stated as a non-invariance statement throughout. **C6 has genuine teeth:** I verified ST10's mechanism — `a01 = a12 = 0` forces `θ₀^{(1,0)} = θ₀^{(1,2)} = 0`, so on profile 1 the generic shift leaves `c₁` at 0 and C6's middle condition fails; the perturbed `θ₀` stays nondegenerate (Pfaffian `= −0.1 ≠ 0`), so ST10 remains inside the Darboux class. Tag `established` is correct: non-invariance is exhibited constructively, invariance is the theorem `div(θ₀∂λ) = 0`. |
| **N2** appH L2576 re-scoping | informational | **CLOSED** | Verified against live bytes at L2243, L2339, L2424, L2531, L2576, L2579 (all quoted above). The re-scoping is accurate: L2243 remains the selection-form support; L2576's `w = δ` is the Gaussian-operator weight related by `h = √ξ w`; secondary support only; neither is a label-space density. Reading (S) stays `input` (row 6). |
| **N3** 328 basis/multiplication-link caveat | informational | **CLOSED** | Carried in the Result consequence, Part 5 ((D-2) bullet + Scope limit), claim 12 and the proposed ledger record. 328 L693-699 / L703 and ledger LF L10110-10111 verified verbatim; the label-collision note is **accurate** (328's (L-1) = density-acts-as-multiplication; (L-2) = a real graph basis, shared). Pins P36-P39 reproduce. |
| **GK-11 correction** | record | **CLOSED** | Recorded in Part 3 in the corrected form, attributed to review-r2, corroboration only, not re-derived, no derivation block added, no classification changed. I re-tested it myself and the corrected verbal condition is **correct and minimal** (flag 3 above). |

**All nine r1 findings, the RESEARCHER-DECISION and all three r2 findings are CLOSED.** Nothing is reopened.

### New findings

**I1 — informational — malformed sha256(16) string in the reproduction pack.**

- **Location.** `proposal-r3.md` L646 ("Verification scripts" → "Expected invariant outputs").
- **Finding.** The proposal states `output_selftest_330_r3.txt` 5,986 B, sha256(16) `d631bd5a6ce19fdac`. That string has **17** hex characters. The actual value is `d631bd5a6ce19fda`.
- **Reason.** A one-character transcription slip. The byte count is correct and the first 16 hex digits match, so the artifact is unambiguously identifiable and no claim depends on it; but the reproduction pack is the artifact future rounds and the orchestrator re-check against, and a 17-character string would produce a spurious MISMATCH on any literal comparison. This is the only malformed hash in `proposal-r2.md`, `proposal-r3.md` or `review-r2.md` (I scanned all three).
- **Required action.** **None required for acceptance.** Corrected value supplied below. If the orchestrator transcribes any hash from this proposal, use the corrected string.

**Observations (not findings; no action required).**

1. The dispatch account says N1 was fixed at "all **five** unqualified predicate sites" but then enumerates six (Result A, Result C, both contrast-table cells, Part 4, claim row 10). The proposal's own N1 table correctly lists six locations, and I verified all six. Purely a miscount in the cover account.
2. Verify `M2` tests only `W = 0`, and its `expected` expression uses the commutator `W@C0 - C0@W` where the proposal's Part 5 formula uses the anticommutator `{W, C₀}`. Immaterial at `W = 0` (both vanish) and no claim depends on it — M4 exercises the `W ≠ 0` branch by comparison against the `W = 0` expectation rather than by asserting an analytic form. The general anticommutator identity is confirmed by my own exact symbolic check and by 327 row 21. Worth noting only for future pack maintenance, so that a later edit does not silently widen M2's apparent coverage.
3. The proposed ledger record's clause "328 labels it '(L-1)', distinct from this package's (L-1)/(L-2)" is **true as written** but compresses away the proposal body's explicit note that the **(L-2) label is shared**. If the orchestrator writes the durable record, the sharing note is worth one clause.
4. The proposal cites 327 "(H3)" at L551-552. The `(H3)` label token itself closes the clause at L553; the quoted clause content is verbatim at L551-552 and pin P39 is correctly placed at L552. The identification of the clause is right; only the range is compressed by one line. Carried identically from r2, which verified it verbatim.

---

## Hard-rule audit — all clear

- **No closure claim.** Stated in "No closure", Part 6, "Status-label recommendation", and the DRAFT's closing scoped status sentence. appH L15-17 reproduced verbatim and unchanged.
- **No status/priority/completion-label change.** The proposal proposes none; `LABEL-CHANGE-PROPOSED` not applicable. I re-read appH L15-17 and ch17 L720-752 live: the labels are exactly as stated.
- **Emergence preserved.** The ambient structure used is a recorded flat-measure **input** (appH L126-133, L3671), not derived geometry; no fundamental metric or non-emergent spacetime is introduced. Decision 8 records this explicitly. Nothing triggers the `REJECT` rule.
- **No invented citations or numbers (rule 7).** Every number traced: 432 B / `3fcf1239a6d3089f` / 1 occurrence / 9× (re-measured by me); 1,820,239 B / 10,981 CR / 10,981 CRLF / 10,982 split elements / 0 bare LF / 4 bare CR in the ledger (re-measured); 72/0 and 10/10 and 56/0 and 9/9 (re-run); `c₁ = 0.58`, `c₂ = −1`, the `a01 = 2` value `2.08`, `0.1750`, `4.2197`, `1.53e-10`, the sweep set `{-2,-1,-0.5,0.5,1,2}`, ratios `[7.85,7.92,7.96]`, rel. err. `2.53e-06` (all reproduced, and the `0.58` and the profile formulas re-derived by hand and symbolically). The one defect is I1, a malformed hash, not an invented number. Every cited work is a repository-internal record read live; no external citation is made, so nothing is "not independently verified".
- **Reading (S) classified `input`, not a derivation** (row 6) — correct; the conditionality is honoured in rows 7, 8, 11b, 12, 13.
- **No definition, assumption, scope statement or status passage is altered.** Confirmed against the live tree: `chapters/` and `bib/` clean at `2de51a3`.
- **Tier audit of existing prose.** No unconditional assertion in the passages this proposal touches that the ledger or the relevant assumption treats as conditional. appH L3653-3659 states the (D-2) identity as a corpus fact and it is one (I re-derived it); appH L3593-3597 states the (D-1) record without a formula, correctly recorded as the (L-1) absence.
- **Milestone: none.** Triggers 1-5 of `MILESTONE.md` assessed independently: 1 does not fire (no missing step derived; `dC^prep/dε|₀`, 327 row 17, verified still **unresolved** at L385); 2 does not fire (no no-go over any class); 3 does not fire (no previously accepted *manuscript* claim shown wrong — the two errors found this round are in my own r2 review text and in a proposal metadata string); 4 and 5 do not fire. This is a conditional clarification and a bounded conflation resolution — explicitly "not a breakthrough" under the 2026-10-14 directive. **No `BREAKTHROUGH` flag.**
- **Package coherence.** The bundled claims genuinely share one derivation chain (the slice/flow duality), one assumption (reading (S)), one set of corpus supports and one verification pack; N1/N2/N3 are three record-level amendments to that single package, not unrelated work bundled to reduce proposal count. No separation requested; no fragmentation to consolidate.
- **Significance.** The package makes a consequential, well-supported contribution of the "important sub-lemma / consistency resolution" kind: it resolves a conflation that 328 recorded as a LEAD and that 327's own text exhibits, and it mints the next derivation-grade target (the branch question). It is bounded and conditional, and is not presented as more.

---

## Scope of what is established

**DERIVED: nothing.** This package derives no step of the matrix-to-modular map. It is a conditional clarification plus a bounded conflation resolution.

**Established (verified by me by independent re-derivation this round):**

- The flow identity `(T_ε(y))_2 = σ²(y)` and hence `T_ε^{-1}(Π) = {σ² = 0}` = the dressed slice (GK-A).
- **The face identification (claim 11a):** (D-1) is the preimage face, (D-2) the image face, of one flow. Rests only on the flow identity plus the corpus's own wording; needs no reading (S).
- The slice height `η = −ε ζ₂|_Π + ε² ζ₂ ∂₂ζ₂|_Π + O(ε³)`; first order a corpus fact (appH L3569-3570), second order derived and confirmed against an exact solve (GK-B).
- `div(θ₀b) = ½θ₀F`, `F = dA`, for general constant antisymmetric `θ₀` and `b = A − ∂G`; `div(θ₀∂λ) = 0`; fails for symmetric `θ₀` (GK-F). A re-derivation of a corpus identity (appH L3657), not new mathematics.
- `det(I + εM) = 1 + ε tr M + O(ε²)`; the (D-2) first-order coefficient **up to the sign convention**, with the corpus transport verified by me to realise the pullback (minus) sign (GK-E, F3 chain).
- `det(I₃ + ∇η ∇η^T) = 1 + |∇η|²` and the surface-measure identity (GK-C).
- The 327-model first-order split for zero and generic `W`, exactly and symbolically, reproducing 327 rows 7/21 and the corpus identity at appH L2909-2912.
- (L-1) stands: the corpus records **no** formula for (D-1) (my own re-scan).
- The classification tally **10 established / 5 conditional / 1 input / 2 unresolved = 18 rows** — recounting the r3 table programmatically gives exactly those row sets.
- The orbit-covariance structure: `c₂` orbit-invariant (theorem), `c₁` not orbit-invariant (exhibited), special shifts can leave `c₁` fixed (exhibited).

**Conditional (on reading (S), an input — not a corpus sentence):**

- `(D-1) = √(1 + |∇η|²)` and `= 1 + (ε²/2)|∇(θ₀b)₂|²|_Π + O(ε³)`, first-order coefficient exactly 0 (GK-C). My GK-11 re-test confirms the vanishing is **not** metric-independent — and now that the minimal block-diagonal condition is confirmed — so (S) is genuinely load-bearing and the `conditional` tags are correct and not over-cautious.
- The 327 consequence, **in both directions**: vacuous at first order under (S)/(D-1); `W = ¼θ₀F ≠ 0` under 327's (H3)/(D-2). Both conditional on 327's *model*; the (D-2) side additionally on the absent basis/multiplication link that 328's record names (N3, now carried explicitly).

**Open / unresolved (unchanged by this package):**

- (L-1) no unconditional (D-1) formula; (L-2) no real graph basis; `dC^prep/dε|₀` (327 row 17), the named missing step; the branch question (which density object the sub-lemma's `W` is); the reading question; routes (a) and (b) in full.
- **Problem A remains `Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived label`, `Completion: PROGRAMME CONDITIONAL`.** Spacetime and the metric remain emergent.

### Relaxations that could still favour the infrared / full-GR derivation, ranked

(Carried from the sources; I rank them, I do not originate them. r3 changes no ranking input.)

1. **The branch question** — determine from 327's (H1)-(H3) and 328's record which density object the sub-lemma's `W` is. *Most promising first step and the cheapest*: a documentation/consistency resolution that decides whether the symmetry clause is vacuous, and it gates the value of everything below. This package localises it but does not settle it. Carry the N3 caveat with it.
2. **The reading question** — replace reading (S) with a derivation from the matrix theory of which ambient density the graph-restriction pairing consumes, or show the clause is density-free. Under the derivation-first directive this outranks everything except item 1, because it converts an input into data and would discharge (L-1). My GK-11 re-test sharpens it: any derivation must say *which* ambient structure the matrix theory selects, and the corrected vanishing condition (block-diagonal in the slice/normal split, minimal set confirmed) tells it what to exclude.
3. **The named missing step `dC^prep/dε|₀`** (327 row 17) — where derivation-grade data would land.
4. **(L-2) a real graph basis / weaker real structure** (328 review-r3 avenue 3).
5. **The density factor from the covariance side** (328 review-r3 avenue 2), correctly gated on item 1.
6. **Record the Darboux-class reality conventions** (328 review-r3 avenue 4) — documentation step, lowest impact, cheapest.

Items 1-2 are upstream of 3-6 on the proposal's own dependency account and on appH L10040-10042 (Problem A gates `ass:Sent-density`, hence G-derived). Per the derivation-first dispatch priority, an attack on item 1 or 2 outranks further sharpening of items 4-6.

---

## Recommended disposition

**Accept the package as recorded; do not integrate this round. Disposition: by-slug ledger record consuming no ordinal.**

- **No manuscript payload.** The proposal's own default is correct and I endorse it a third time: the headline is conditional on an interpretive reading that is not a corpus sentence, and the route-(b)/Missing-step neighbourhood (appH L3557-3732) is scope-sensitive.
- **The proposed by-slug ledger record is accurate** and I checked it line by line against live bytes: the claim statement, the evidence classes, the standing caveat, all six "Record carries" items (i)-(vi), the scoped status sentence, "ordinal 234 stays free", "Spacetime and the metric remain emergent" and "Milestone: none". It carries N3 beside the (D-2) branch, the N1 qualifier in the corrected non-invariance form, the N2 re-scoping, the corrected tally and the GK-11 verbal form. Two optional one-clause improvements are noted in the observations above (the shared-(L-2) note; use the corrected hash if any hash is transcribed).
- **The optional DRAFT should not be integrated on the strength of this review.** It is byte-unchanged from r2, correctly conditioned and branch-caveated, but the proposal itself marks it not-for-integration until a gatekeeper ACCEPT *and* author sign-off. The forward-looking requirement stands: at any future integration its branch sentence must carry the N3 caveat, and a build scan against the 2pt Overfull threshold is required.
- **This ACCEPT is a review verdict, not merge approval.** Only the author merges; nothing here is spliced.

---

## Scan debt

**Not discharged. The debt stands at ordinal 234.**

Protocol 3 requires a literal full scan of every current `chapters/**/*.tex` file when (a) every 5th integrated item, (b) a milestone verdict, (c) the proposal changes a definition, assumption, scope statement or status passage, or (d) the digest is stale or `dirty-chapters: yes`.

None fires: `DIGEST CURRENT` with `dirty-chapters: no` and a matching tree-hash (re-run by me); I claim **no** milestone; the proposal alters no definition, assumption, scope statement or status passage (verified against a clean `chapters/` and `bib/` at `2de51a3`); and **no payload is integrated this round**, so no integrated item is added. The package is not marked `STRUCTURAL`, so the fundamentality full-scan trigger does not apply either.

**Disposition stated explicitly, as required:** my verdict is a **bare ACCEPT**, and the disposition is a **by-slug ledger record consuming no ordinal**. Therefore the protocol-3(a) literal full scan is **not** triggered by this round and the debt is **not** discharged — it stays pinned at ordinal **234** (frontier L190 `next_full_scan_ordinals_post328_329slug: [234]`), to be discharged at the next ordinal-consuming integration. This is the same outcome the r2 review reached by a different route (there, a non-bare verdict; here, a bare ACCEPT with a by-slug disposition). The chunked-scan-agent / substitute-protocol question remains an open author question and is not resolved by this review.

---

## Corrected snippet

No new physics or assumptions are needed for any finding in this round. One documentation correction:

**I1 — `proposal-r3.md` L646, the selftest output hash (17 hex characters → 16):**

```
Expected invariant outputs (captured in `output_verify_330_r3.txt` 5,140 B, sha256(16)
`5ce24e076c62f3c9`, and `output_selftest_330_r3.txt` 5,986 B, sha256(16) `d631bd5a6ce19fda`):
```

(Only the final string changes: `d631bd5a6ce19fdac` → `d631bd5a6ce19fda`. The byte count 5,986 B is already correct, and the first hash `5ce24e076c62f3c9` is already correct.)

**Optional, if the orchestrator writes the durable record** (one clause each; no new physics):

```
... 328 labels it "(L-1)" (density-acts-as-multiplication), distinct from this package's
(L-1); the (L-2) label (real graph basis) is shared with 328's record.
```

---

*Review performed read-only. No file in the repository was created, modified, staged or committed; `chapters/`, `bib/`, `namcg-book7.tex`, `scripts/`, `reports/` and every proposal file are untouched. My verification scripts were run from a temporary directory outside the repository (I hold no write tool in this session and my operating rules keep me read-only on the repository), so they are not persisted for re-run; every check is named above with its inputs and result so it can be reproduced. The only deliverable is this review text.*