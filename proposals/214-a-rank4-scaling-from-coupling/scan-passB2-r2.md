SCAN PASS B2 | appH L3301-6582 FULL | contradictions: none | prior-claim candidates: none

I read every line of `chapters/appH-microscopic-proofs.tex` L3301-6582 with the Read tool, and checked them against the 214 payload. Nothing in this range contradicts the payload, no labels are duplicated, and I found no prior-claim error. As instructed, this pass issues no verdict.

## Pins (re-verified at the start and the end)
- `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/appH-microscopic-proofs.tex`: sha1 d10cee0251cc955ae38193bc305f00ff68dfe036 (matches), 6582 lines. L3301-6582 is 726181 bytes.
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/214-a-rank4-scaling-from-coupling/payload_src_r2.tex`: sha1 f656799896cf04b7b865c73282c62ad466c5e3bd (matches). It has 35 lines, I read it in full, and it contains no `\label`.

## Coverage log (Read tool; very long lines read a few at a time)

| Batch | Lines | Content |
|---|---|---|
| B1-B8 | 3301-4101 | Problem D: Poisson-frame metric, FP determinant, Stueckelberg/Killing form, HKK class, commutant labels; L3994 (iv) A_{4,12}; non-degeneracy, Presentation-A selection of V, one-loop datum, ghost vector block, holonomy |
| B9-B12 | 4102-4355 | Problem E: phases, reflection positivity, contours, rigidity, compact-member kernels, relative determinant; E Status |
| B13-B21 | 4356-5592 | Problem F: J threshold, U(4) block, ΔZ, Fin sign, fibre levels, c^TT, trace channel, Alternate-scope N0 |
| B22 | 5593-5742 | Problem G: ledger, Status, replica obstruction, edge entropy, row length, stacked rows |
| B23-B27 | 5743-5798 | G, very long paragraphs: frame average, selection rule, pencil spectra, moment map, profile/frame locus, pushforward, beta family, Gram non-identifiability, mutual information, exact D=3 law, coherence laws |
| B28 | 5799-6243 | G closing summary; Problems H, I, J; Problem N header |
| B29 | 6244-6459 | N: Missing step, chart-family labels (L6267, L6319), induced Weyl term, Lambert zeros, spectral positivity |
| B30 | 6460-6582 | L6461 MQM realization, L6463 kinetic-sign no-go, completion class, mass-resummed thresholds, N Status, sec:status-not |

Journal: `C:/Users/redgi/AppData/Local/Temp/claude/s/770595257545/scratchpad/passB2-214-journal.md` (entries B1-B30).

## Status lines in range, quoted verbatim
- **E** (L4107): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." E Status (L4353-4354): "Remains Assumption~\ref{ass:lorentzian}."
- **F** (L4360-4363): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope result: treating G_eff as an input leaves F OPEN and does not satisfy the matrix-derived criterion."
- **G** (L5597-5600): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope results: G-model and G-external support at most a scope-limited model; G remains OPEN and neither satisfies the matrix-derived criterion." G closing summary (L5802): "Problem~G remains open and PROGRAMME CONDITIONAL."
- **H** (L5808): "Status: OPEN. Priority: OPTIONAL within the phenomenological scope."
- **I** (L5934): "Status: OPEN. Priority: OPTIONAL falsifiable phenomenological extension; prerequisite only if drag is claimed as derived or predicted."
- **J** (L6079): "Status: OPEN. Priority: OPTIONAL within the stated ECG model."
- **N** (L6243-6244): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." N Status (L6573): "Remains Assumption~\ref{ass:EFT-a2}."

The payload says it "close[s] nothing in Problem A", so it leaves every one of these labels unchanged.

## Findings

**Contradictions with the payload: none.** The places that touch the payload's subject matter are these:

- **L3994 (iv) A_{4,12}.** I re-derived the squared adjoint actions: ad0² = diag(0,0,1,1), ad1² = −diag(0,0,1,1), ad2² = ad3² = 0. The algebra therefore admits only time directions that are not of split type, which agrees with the payload's "signs w_k, not of split signature".
- **L6267 and L6319.** These mention a "rank-4 chart family of Section~\ref{sec:status-A}". That is the Weyl-pair Q_{α,n} chart family, and its plain `U_0` is the flip. The payload's calligraphic `\mathcal U_0` (introduced at appH L1882) is a group of unitaries, and its `U` is an implementing unitary or antiunitary. The objects are different and appear in separate paragraphs, so they do not conflict. L6326 sends the label question to the Section A Missing step, which the payload leaves as it is.
- **Assumption `ass:dictionary`.** It is cited as a Presentation-B conditional (L6045), as a recorded kinetic-sign input (L6461), and in a no-go result that keeps "Problems~A and~N remain open" (L6463). The payload says it does not derive `ass:dictionary`, which is consistent with all three.
- **L5642** says the G route "depends on Problem~A". The payload leaves A open, so this is consistent.
- No line in the range cites S_2/S_3/S_4, ΔS, δ_t, the class T_c, `def:rhoD`, or the scaling property in a way the payload changes.

**Duplicate or conflicting labels: none.** There are 598 `\label` definitions across `chapters/*.tex` with 0 duplicates; 8 of them fall in L3301-6582, and the payload adds none.

**Status text the payload would contradict: none.**

**Prior-claim candidates: none.** I spot-re-derived these claims and each holds:
- B[1−kr²] = (16/3)k³r³ and F/r³ = 2k − 16αk³ (Problem J).
- The small-x expansion x^{-1/2} + 1/2 + √x/12 (Problem H).
- Υ = 10 and m0² = 2Λ_UV²/L for minimally coupled scalars; Υ_*(0) = π/2 at x = ±i (Problem N).
- The quartic value −t⁴/(4g²) on the stated ray (L6461), and the zero at x ≈ 0.909 for c = 1.2 (L6482).
- Z = ½Δ(λ), giving 3/200 and 117/4000; 2 − ln 6 = 0.20824; |ρ|²-threshold 1/√6; (λ−2)²(λ+14)(λ+22); the values 2560 and −45056; 9/17 and 81/145; D_eff = 338/109 and 1488 at L = 40.

**Minor notes (pre-existing, cosmetic or style; none affects the payload):**
1. **Missing blank lines before `\paragraph`.** There is none at L4542/4543 or between L6464 and L6465, and L6494-6495 has a double blank line.
2. **Hard-coded chapter number.** L5602 has "Chapter~12" where a `\ref` should be used.
3. **Self-corrections already in the text.** The sign correction at L5378 (re-derived) and the regime correction at L5428 are flagged in the prose; neither is material.
4. **Notation overload.** Plain `U_0` (flip, appH L421-631 and L6271) and calligraphic `\mathcal U_0` (L1882 onward and the payload) share a symbol. This was already recorded in pass 209 and is not a conflict.

END OF SCAN PASS B2 214
