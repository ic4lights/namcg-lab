VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 0/0

## Verdict
The correction is sound. E1–E6 put the tier of the integrated P-pairing sentences back in line with the integrated item-217 sentence (L2931) and the item-218 sentence (L2956). They add no new mathematics, no new assumption and no label change. The mechanics reproduce exactly. Two minor wording revisions are still required: the E4 transfer sentence has to move so it stops interrupting the antecedent of the P computation, and L2922 needs "here". The verdict is **provisional on the 3(a)/3(c) full scan** (split passes A, B1 and B2, which have not been run). PRIOR-CLAIM-ERROR / M3 stays on the record as the error this package is correcting. No new prior-claim error was found.

## Source reading
- **Method:** digest plus targeted reads. This is **not a full scan.** Ordinal 143 is a 3(a) ordinal and the package changes definitional and scope passages (3(c)), so the split-pass full scan is mandatory and is dispatched separately.
- **Tree state:**
  - HEAD 8a505a4.
  - Live appH re-hashed: sha1 6d3f5fcc7065e53bec982651106bb991ba56c1a0, 1,334,514 B, 6,721 lines. This equals the PRE pin.
  - `git status` shows only appH modified in `chapters/` and `bib/` (items 211–218, as expected).
- **Read in full:**
  - appH L2686–2760: the block-class closer, the rotation-covariant/reflection paragraph, the DtN and area-response paragraph, the Gauss-law edge paragraph including "Pairing", and the edge-integral paragraph.
  - appH L2900–2960: the item-216 paragraph, item 217 (Dirac and reflection), item 218 (conjugate of the half-space state), and the start of the next paragraph.
  - appH L2199–2214: the B label.
  - ch17 L660–668: the Problem B item.
  - Review 218-r1 (P1, Corrected snippet, avenues) and review 218-r2 (Findings, avenues).
  - Ledger ## 218 and the ## 217 m3 entry.
  - run-cycle M3 handling.
  - `proposal-r1.md` and `splice-r1.txt`.
- **Targeted greps:** every `\(P\)` occurrence in appH, and "half-space", "doubled by", "glued to its image" across `chapters/`. Nothing was unreadable.

## Claim under review
- **Claim:** six replace-type edits to integrated appH prose.
  - E1, E2, E6 re-tier "the reduced density matrix … is [the P-doubled integral]" as "is taken here to be". E1 adds a forward reference to the item-218 paragraph.
  - E3 re-scopes the DtN conclusion (L2715) to the pairings actually computed, P and the chart alone, and states that the P_* comparison is not made.
  - E4 re-tiers the L2717 definition as "defined with" and adds a transfer of the first-order replica data to ρ_D defined with P_*.
  - E5 replaces the L2748 "Pairing" sentence, which was false for the n_D Dirac fields, with a P_* clause covering the whole content and a P clause covering the bosonic sectors only.
- **Original target:** Problem B. Ledger label (appH L2202–2205), verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." The ch17 L664 item is "Problem~B: derive the fixed-volume tensor-block stationarity from the microscopic action, not only for conformal variations."
- **Classification:** correction of the integrated record. No label change.

## Checks performed
**Reproduction pack (re-run by me):**
- `payload_kit.py selftest`: SELFTEST PASS, 23 controls fired.
- `edit219_r1.py`: rc 0, and its output is identical to the recorded `edit219_r1-output.txt` after CR normalisation.
  - E1–E6 each applied exactly once, with deltas +135/+17/+179/+188/+190/+17.
  - Command deltas are as stated.
  - Backslashes 72558 → 72575.
  - 0 control bytes. CRLF count 6721 is unchanged.
  - Guards CLEAN, with 19 CTRL-FIRED.
  - It writes only inside the proposal folder. Live appH is unchanged after the run (re-hashed 6d3f5fcc…).
- `test_pins_r1.py`: TEST PASS.
  - The inverse replacement reproduces the PRE pin.
  - Changed lines are exactly [2701, 2708, 2715, 2717, 2748, 2907].
  - The corrupted-POST control fired.
  - Probe counts match.
- `cert219_r1.py` (scratch directory outside the repo): CERT219 PASS.
  - rc=[0,0,0,0], 571 pages.
  - 0 undefined citations, 0 undefined references, 0 multiply defined.
  - Overfull hbox: total 0, >2pt 0.
  - All 9 new-wording probes = 1. All 4 old-wording probes = 0, and both controls fired.
  - `git diff --check` rc 0, and its control fired.

**Independent POST recomputation** (my own script; backslashes built from `bytes([92])`, not a heredoc):
- The six OLD strings each occur once in PRE, and the NEW strings occur 0 times in PRE.
- POST sha1 b3f1f3d8f267f0e9820619c6d46afbd43a4f77ee, 1,335,240 B, +726 B. This equals the shipped spliced file.
- Lines 6721 → 6721. CRLF 6721, bare LF 0, no BOM, 0 control bytes.
- Changed lines [2701, 2708, 2715, 2717, 2748, 2907].

**Forward references:**
- "conjugate of the half-space" occurs exactly once in PRE, in the L2943 heading "The conjugate of the half-space state and the matrix gauge transformations". In POST, "the paragraph on the conjugate of the half-space state" occurs twice (E1, E3), and both resolve uniquely to that heading.
- "the paragraph on Dirac fields and the reflection of the slice" occurs twice (E4, E5) and resolves to the L2928 heading.
- No `\ref`, `\label` or `\cite` is added.

**Mathematical re-verification:**
- **E3.** The L2715 text compares Q_+ with Q_- (the chart alone, a^μ identified) and with Q_-∘P. The RDM of Ψ_- built with a pairing π equals the background integral iff Q_+ = Q_-∘π, by the paragraph's first sentence. The failure at the sampled degree-3 directions therefore licenses exactly "not the RDM defined with P or with the chart alone". Nothing was computed for P_*, and E3 says the comparison is not made. Accurate.
- **E4 transfer.** I re-derived it from the 216 identity (L2909–2911) with P_* in place of P (licensed at L2935: "It applies equally to the bosonic part, since P_* commutes with R_π and I").
  - For a rotation-invariant direction, the first-order coefficient fields are R_π-invariant, so c_{+-} = c_{--} = 0 for either pairing.
  - Then ℓ_n[doubled] = ℓ_n[c_{++}] = ℓ_n[c] for both pairings, at every n and every value of the proper-time limit.
  - The hypotheses hold in the L2717 setting:
    - constant Θ̄ is the radial block class with F and b constant;
    - n_D = 0;
    - ϖ is rotation-invariant (L2691/L2695: Θ is invariant under the rotation acting on the chart and the index together);
    - the vector index is glued without rotation;
    - the fixed-state replica is one of the three recorded replicas.
  - The flat-cone area response is first-order replica data, so it transfers. The transfer is the L2931 last clause transcribed, not new mathematics.
- **E5.** L2931 (exact, for general F and b) gives two facts. P_* preserves the bosonic coefficient fields and the Dirac kernel. P preserves the bosonic fields but reverses Θ^{12} in the kernel. L2935 and L2939 give that P_* acts on the cover with the recorded Dirac gluings.
  - So "the doubled integral with P_* is the background integral for the whole content" is exact.
  - "With P it is so for the bosonic sectors only" is exact.
- **E5 tier (the "smuggling" question).** "the reduced density matrix defined with the pairing P_*" uses the same naming convention as the integrated L2935 phrase "ρ_D defined with P_*". It asserts the identity doubled-integral = background, which is exact. It does not assert that P_* is the conjugation. L2931 records that defining with P_* assumes this, and L2956 discharges it only under (I). No unconditional claim is smuggled in. The same holds for E3's "defined with".
- **Status tokens.** None changed. The closers at L2710, 2723, 2750 and 2926 are untouched.

**Literature:** no citations added. citecheck is not applicable.

## Findings
1. **Severity: minor (required).**
   - **Location:** E4 (POST L2717).
   - **Finding:** the transfer sentence is placed between the P definition and "Then Tr ρ_D^n is the integral on the n-sheeted cover with these doubled data…".
   - **Reason:** "Then" and "these doubled data" now follow a sentence about P_*. Readers can attach the P computation that follows (the doubled metric perturbation "δG below the slice and its reflection above it") to P_*. That is exactly the attribution this package exists to make clean. The sentence also states a "same data" conclusion before the data it is compared with have been computed. The content is correct; the placement is the problem.
   - **Required action:** keep the E4 tier change ("defined with the reflection \(P\)"). Move the transfer to L2721, after the sentence that ends "…breaks these statements)." (the anchor "breaks these statements)\. Along these directions" occurs once). Wording is in the Corrected snippet. The bytes are essentially the same, the changed-line set becomes {2701, 2708, 2715, 2717, 2721, 2748, 2907, 2922} with item 2 included, and POST must be re-pinned and re-certified.
2. **Severity: minor (required).**
   - **Location:** L2922 (item 216), "the invariance of their replicas under \(P\) with the recorded gluings is not examined".
   - **Finding:** the paragraph two positions later (L2931, L2939) examines exactly this and records the failure at zeroth order. Read globally, the sentence now conflicts with integrated text.
   - **Reason:** it is not a tier error, and the researcher's classification is correct. It is a stale record about the same P/Dirac pairing this package corrects, and the fix costs 5 bytes inside a package that already carries the 3(c) scan. "Smallest accurate record" favours fixing it now rather than queuing another item.
   - **Required action:** change "is not examined;" to "is not examined here;".
3. **Severity: none (recorded).**
   - **Location:** E2 (L2708).
   - **Finding:** in "…break the invariance under P, so its reduced density matrix is taken here to be the integral…doubled by P", the "so" now reads as justifying the contrast with the background integral, which is how it read before. That is acceptable, and no action is needed.
   - **Also recorded:** E3 attributes P_* to the item-218 paragraph, and E5 attributes it to the item-217 paragraph. P_* is introduced in both (L2931, L2944), so both attributions are valid.
4. **Scan proviso.** The 3(a)/3(c) full scan is pending. My greps found no instance outside appH ("half-space", "doubled by" and "glued to its image" occur only in appH). Within appH, the other `\(P\)` hits are either different symbols (L1938, 1941, 2121, 2493, 2565, 4399) or true as stated: L2701 second sentence, L2706, L2710/2926 scope lists, L2715 computation, L2721 chart-alone, L2748 first sentence, L2854 "not established", L2909, L2939, L2952, and L2956, which is already conditional. The verdict is provisional on passes A, B1 and B2.

## Scope of what is established
- **Correction (record-level):**
  - The P-doubled integral is the object taken as ρ_D in the L2701, L2708, L2717 and L2907 paragraphs. That is definitional.
  - Which pairing gives the conjugate is not derived. Under (I) it is P_* (item 218, PROGRAMME-CONDITIONAL).
- **Exact, in integrated text:**
  - The background integral is not the RDM defined with P or with the chart alone on the sampled degree-3 directions about constant Θ̄.
  - The P_*-doubled data equal the background data on the radial block class for the whole content, and the P-doubled data do so for the bosonic sectors only.
  - For rotation-invariant ϖ, ρ_D defined with P_* has the first-order replica data of ρ_D defined with P. The L2717–2721 area response (c_A = N_tot/6; c_A − c_T = 4 at n_D = 0 on nonconstant directions) therefore holds for ρ_D defined with P_*.
- **Not established (still open):**
  - the DtN comparison with P_* at L2715;
  - the P_* versions of the conditions at L2704–2706;
  - which pairing is the conjugation without (I).
- Problem B remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL. No label change is proposed, and none follows.

## Open avenues (ranked)
1. Recompute the connection-sector conditions (L2704–2706) and the DtN comparison (L2715) with P_*. This is positive-aimed and uses recorded inputs only. It would turn E3's "not made here" into a result in one direction or the other.
2. Decide between the OS reading (input (I), which selects P_*) and the gauge-fixed Krein/BRST-majorant reading of the half-space state (which selects the chart alone, treated at L2721). This is the hypothesis whose relaxation decides the pairing without (I).
3. Replica selection at (N_s, n_D) = (6, 2). This is gated on Problem A.
4. P_* reflection positivity on radial backgrounds at first order in t, beyond two-point functions at constant Θ̄.
5. The locality assumption of L2922 and L2937.
6. (Lowest) Lemma O at finite N.

## Recommended disposition
Revise once (both items are wording only), then integrate after the 3(a)/3(c) scan passes come back clean.
- **Current pins (r1, verified):**
  - PRE 6d3f5fcc7065e53bec982651106bb991ba56c1a0 (1,334,514 B)
  - POST b3f1f3d8f267f0e9820619c6d46afbd43a4f77ee (1,335,240 B, +726 B, 6,721 lines)
- r2 must regenerate POST with the E4 split (E4a/E4b) and the L2922 "here". It must then re-run `test_pins` with the new changed-line set and `cert` (0 overfull >2pt, 0 undefined, new probes present and old probes absent), and re-pin PRE at integration time.
- After integration the M3 flag for L2701, L2708, L2715, L2717, L2748 and L2907 clears.

## Corrected snippet
No new physics and no extra assumptions.

E4a (L2717), replacing E4 NEW:
```latex
\(H_-\), defined with the reflection \(P\) of the preceding paragraph: the integral over \(H_-\) glued to its image under \(P\).
```
E4b (L2721), with OLD `breaks these statements). Along these directions`:
```latex
breaks these statements). Since \(\varpi\) is rotation-invariant, the same holds for \(\rho_D\) defined with \(P_\ast\), which has the same first-order replica data by the paragraph on Dirac fields and the reflection of the slice. Along these directions
```
L2922, with OLD `with the recorded gluings is not examined; for`:
```latex
with the recorded gluings is not examined here; for
```
E1, E2, E3, E5 and E6 stay as in r1.

All paths referenced are under `C:/Users/redgi/Projects/namcg-lab@gpu/`: `proposals/219-b-p-pairing-tier-correction/{proposal-r1.md, splice-r1.txt, edit219_r1.py, test_pins_r1.py, cert219_r1.py, appH-spliced-r1.tex}` and `chapters/appH-microscopic-proofs.tex`. My independent check script is at `C:/Users/redgi/AppData/Local/Temp/claude/s/770595257545/scratchpad/indep219.py`.

END OF REVIEW 219-r1
