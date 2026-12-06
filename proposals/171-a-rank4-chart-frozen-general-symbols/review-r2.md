VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
Round 2 fixes all three required round-1 findings with wording and notation changes only. The diff from r1 to r2 contains exactly the listed hunks H1 to H7. The mathematics I verified in round 1 is unchanged. The new closer meets the convention, and the splice, backslash survival and certificate all re-verify byte for byte.

## Source reading
- **Mode:** digest plus targeted reads. A full scan is not due: the next cadence scan is at ordinal 98, and the payload changes no definition, assumption, scope or status passage.
- **Digest:** `make_digest.py --check` printed `DIGEST CURRENT`. It is compact and shows `dirty-chapters: yes`, which comes from the accepted item-170 integration (ordinal 94) that the author has not yet committed. I therefore read the working tree directly.
- **PRE re-hash:** I re-hashed the working-tree `chapters/appH-microscopic-proofs.tex` myself: sha1 `352d3688db65e5bd11e5ba45e2de13c94e607286`, 1,056,058 B. It matches the pin.
- **Read in full this round:**
  - `proposal-r2.md` and `review-r1.md`.
  - appH L705–712, L745, L842 and L893 (the closer precedents and the item-170 closer).
  - The extracted `sec:status-A` (appH L13–905), used for the notation-collision greps.
  - The diffs `factor171.py` → `factor171_r2.py` and `ops171.py` → `ops171_r2.py`.
  - The shipped r2 outputs of all six pair runs.
- The round-1 reading record (appH L1–40, L138–219, L636–902; ch17 L368–393) still applies, because PRE is unchanged.
- No file was unreadable.

## Claim under review
- **Claim:** unchanged from r1.
  - The exact factorization x = M∘φ.
  - Map-comparison lemmas (a) and (b), with constants σγ(σ)^{1/2} and σ(1+σ)γ(σ)^{1/2}.
  - The first power of σ is attained in the map comparison.
  - G1: the telescoping bound, its window form σγ^{1/2}L_σ, and the combined bound with K_Nε^N.
  - G2: exact order-0 cancellation, the 𝒟_n decomposition, the closed form and bound for 𝒟_1, and relative order at most εσ = ℓ/t up to the truncation term.
  - Transport to Weyl pairs.
- **Sub-target:** C11 (chart against frozen products for general symbols).
- **Original target:** Problem A's Missing step (appH L895–902 at PRE), together with ch17's requirement of an "error at each order in Θ".
- **Status:** Problem A, verbatim from appH L16–17: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." ch17 gives "OPEN; CRITICAL PATH for the matrix-derived label". The two agree.

## Checks performed
1. **Byte diff r1 → r2 (my own check, `scratch/gk171/r2diff.py`).**
   - I applied H1–H7 independently to the pinned `payload_src_r1.tex` (sha1 `dcd86dd4`). The result equals `payload_src_r2.tex` (sha1 `d5618c4b`, 7,341 B) exactly.
   - Hunk counts: H1 ×1, H2 ×1 (two "at most" insertions in one sentence), H3 ×4, H4 ×2, H5 ×6, H6 ×1, and H7 ×1. H7 splits the inline definition into "\(\mathcal D_n\) is \(…\)".
   - No other byte changed. Backslashes go from 651 to 659 (+6 `\mathcal`, +2 from the H7 split, and −6/+6 for `\kappa`/`\gamma`), which matches.
2. **Residual symbols in the payload.**
   - Bare `D_[0-9n]` (not preceded by `\mathcal `): 0. `\kappa`: 0. "closer to": 0. OPEN, PROGRAMME and CRITICAL: 0.
   - `\mathcal D`: 6. `\gamma`: 6.
3. **Collisions in `sec:status-A` (L13–905).**
   - `\mathcal D` / `\mathcal{D}`: 0. `\gamma`: 0. `\vartheta_*`, `L_\sigma`, `n_\Phi`, `\phi_\sigma`, `K^\sigma`: 0.
   - The 3 `D_1` hits are item-170 fields, which are now distinct from the payload's 𝒟_1.
   - `\Gamma` occurs only at L347 and L519–523, as a different, local object. It is defined locally in the payload, as in r1.
   - `\mathcal N` in the payload is the integrated item-170 symbol, used unchanged.
4. **Re-derivation of the changed claims.**
   - H2 ("at most of order"): this only weakens an upper-bound statement, so it is correct.
   - H7: the same definition of 𝒟_n, now parallel to "K^σ_N is K_N …".
   - Renames: γ(a) = ∫₀¹(1−τa)⁻⁴dτ = ((1−a)⁻³−1)/(3a) = (3−3a+a²)/(3(1−a)³), re-derived by hand.
   - The r1 re-derivations of K1–K9 (review-r1 checks 1–10) stand unchanged, because no mathematical content moved.
5. **The new proposal-prose statement on G2 and G1.** I extracted all 24 (pair, σ, ε) points from the six shipped r2 pair outputs.
   - G1/‖Q_*g‖ ranges over 3.42e−4..0.133 and G2/‖Q_*g‖ over 0.0632..1.349. G2 > G1 at every point.
   - The minimum of G2/G1 is **3.665** (BC, σ = 0.5, ε = 0.2), so the stated "G2/G1 ≥ 3.7" is rounded up. See minor finding 6.
   - My round-1 off-default runs give ratios of 44 and 72.
   - The statement is framed as an observation: "in the tested range…", with "no comparison of the actual sizes of G1 and G2 is claimed". Its causal gloss is borne out by R2chart ≈ G2 in the outputs. Nothing like it enters the payload.
   - Correction to review-r1: the lower end of the G2 range is 0.063, not 0.065.
6. **Relabelled scripts.**
   - The diffs from `factor171.py` and `ops171.py` touch only comments, check-label strings, and the helper renamed from `kappa` to `gamma`. There are no arithmetic changes.
   - `gamma` shadows nothing: the scripts import only `sys`, `math`, `time` and `numpy`, and `math.gamma` is not used.
   - `relabel171_r2.py` reproduced the pinned hashes (`2826744a`, `6b79bbf1`), and its hash-drift control fired.
   - The shipped `compare` output reads PASS, with its control fired.
7. **Reproduction pack (re-run).**
   - `payload_kit selftest`: PASS (23 controls).
   - `derive171_r2.py`: the hunk counts listed above. Stale-text CLEAN; 5/5 stale-text controls fired; the negative control was silent. Command-name delta {\kappa −6, \gamma +6, \mathcal +6}.
   - `factor171_r2.py`: PASS = 28, FAIL = 0, 3 teeth fired. Identical to the shipped output.
   - `ops171_r2.py ctrl`: PASS = 6, 1 tooth fired, C7 exponent 0.993. Identical to the shipped output apart from timing.
   - `ops171_r2.py BC2`: identical to the shipped output apart from timing. It contains the minimum-ratio point.
   - `make171_r2.py`: guards CLEAN; 23 kit controls plus 5 forbidden-token controls fired; the negative control was silent; the escape-survival and required-token controls fired.
   - Hashes: INS `c2703432…`, 7,405 B, CRLF = 63; POST `19931a9a…`, 1,063,463 B.
8. **My own splice check (`scratch/gk171/splice171_r2.py`).**
   - The anchor occurs exactly once, at PRE L895. It is preceded by the item-170 closer and one blank line.
   - `replace(anchor, INS + anchor)` equals POST. POST − PRE = 7,405 = INS.
   - The payload is ASCII, has no BOM, no bare LF or CR, no control bytes, and ends in CRLFCRLF. Source with CRLF plus a trailing blank equals INS.
   - All 659 backslashes survive.
   - There is no `\label`, `\ref` or `\cite`.
   - The proposal's LaTeX block equals the payload source.
   - There is no process language.
9. **Certificate (out of repo, scratchpad `cert171r2`).**
   - rc = [0,0,0,0]; 0 undefined citations or references; 0 multiply defined; 0 bibtex warnings.
   - Overfull hbox: total 0, none above 2 pt.
   - 499 pages, 3,618,470 B; probes 1/1/1; the diff-check control fired. **CERT PASS.**
10. **Status labels.** The payload contains no status label, and nothing else in the manuscript is touched. Literature: none cited and no BibTeX change, so `citecheck` does not apply.

## Findings
**Round-1 findings:**
1. **Finding 1 (major): resolved.**
   - H1 is the corrected snippet verbatim.
   - Result item 4 of the proposal now disclaims any comparison of sizes, and records the tested-range dominance of G2 only as an observation.
   - No comparative between G1 and G2 remains in the payload or the proposal. Line 31's "dominated by the chart truncation remainder" is a supported observation about G2's composition, not a G1 against G2 claim.
2. **Finding 2: resolved.** D_n and D_1 are now 𝒟_n and 𝒟_1 in the payload and the scripts. There are no bare residues and no collisions.
3. **Finding 3: resolved.** κ(σ) is now γ(σ) at all 6 sites. γ is unused elsewhere in the section, and κ there keeps its ordering-parameter meaning.
4. **Finding 4 (optional): adopted, and it satisfies the convention.**
   - CLAUDE.md requires one scoped status sentence and no repetition of a fixed critical-problem list. The closing sentence meets both:
     - it scopes the result (exact identities and explicit-constant bounds for compactly supported symbols in the slab);
     - it lists what is not established;
     - it ends with an unambiguous non-closure statement, "it closes nothing in Problem~A".
   - That form is established in this section at L711–712, L745 and L842, all gatekeeper-accepted and integrated, and also at L4424 for Problem G.
   - It cannot be read as closure or as a status change. It also avoids the "repeated closing status lines on consecutive paragraphs" that review-method item 7 flags: the directly preceding item-170 paragraph ends with the explicit "remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL".
   - The full labels remain in the ledger header (L16–17). Restoring the explicit closer is **not required**.
5. **Finding 5 (optional): not applied.** That is acceptable under D4/D8: L893 remains literally true as a statement about its own paragraph, and the new paragraph follows it directly.

**New findings this round:**
6. **Severity: minor (not required for integration).**
   - **Location:** proposal-r2 Result item 4, "G2/G1 >= 3.7".
   - **Finding:** the measured minimum is 3.665, at BC with σ = 0.5 and ε = 0.2.
   - **Required action:** none for the payload. Any reports-side record (ledger or frontier) should write "≥ 3.66" or "about 3.7".
7. **Severity: minor (optional, wording).**
   - **Location:** the payload closer, "…they do not cover …, and it closes nothing in Problem~A."
   - **Finding:** the switch of subject from "they" to "it" has no explicit antecedent. It mirrors the L712 precedent exactly ("These are … and it closes nothing in Problem~A"), so it is consistent with the section.
   - **Required action:** none.

## Scope of what is established
**Proved (exact, within the matrix-derived chain; no inputs beyond the recorded background, the Weyl pair and item 170):**
- x = M∘φ, and Q(x_k) − Q_*(x_k) = N_k.
- Lemmas (a) and (b) with explicit constants σγ(σ)^{1/2} and σ(1+σ)γ(σ)^{1/2}, for C¹ symbols with compact support in the slab, at every ℓ.
- First-order attainment in σ of the map comparison, for every nonzero window profile. This is not claimed for G1.
- The G1 operator bound and its window form σγ^{1/2}L_σ, and the combined bound against the frozen Moyal series with relative error σγ^{1/2}L_σ + K_Nε^N.
- The G2 decomposition with exact order-0 cancellation, the closed form of 𝒟_1 and its bound, and the σ-dependent part of G2 being at most of relative order εσ = ℓ/t up to the truncation term.
- Weyl-pair transport by conjugation.

**Not established:**
- the coordinate symbols and their recorded window norms;
- closed forms of 𝒟_n for n ≥ 2;
- uniformity as s → r_*;
- C9;
- the continuum limit;
- selection of the Weyl pair (α, n), the ordering datum or κ;
- fluctuations;
- identification with H_D or U_ent.

**Classification:** a DERIVED sub-lemma within a PROGRAMME CONDITIONAL problem. Problem A remains "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- There is no label change and no milestone trigger.
- It is not a breakthrough: it treats the C11 sub-edge for window symbols, not a critical-path step.
- Spacetime stays emergent.

**Ranked next avenues (unchanged from r1):**
1. Localized coordinate symbols χx_k, recovering the recorded window norms (appH L747–842) with explicit cutoff errors.
2. A closed all-order 𝒟_n, giving an exact per-order G2 identity.
3. A matrix-only form of lemma (b), via [X_{2,3}, Q(f)] and p − p_*.
4. C9 and the higher-order D-transcription constants.
5. The continuum limit and selection, which this package does not touch.

## Recommended disposition
Integrate as-is: payload `payload-r2.bin` (INS `c2703432e2c2a093c42ed9c5a1f55e1ec69729c6`, 7,405 B), spliced immediately before the unique `\paragraph{Missing step.}` anchor (PRE L895).
- Expected POST: `19931a9aeb672a4609f7ca6bf4b94c75e2d8ed3c`, 1,063,463 B.
- The integrator must re-verify PRE = `352d3688…` before splicing.
- The reports-side C11 record may change to "treated for compactly supported window symbols (G1 relative O(s/r_*), G2 relative at most O(ℓ/t) plus truncation); coordinate symbols and closed 𝒟_n (n ≥ 2) open". Use 3.66 for any quoted G2/G1 minimum.

## Corrected snippet
None required.

Files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\171-a-rank4-chart-frozen-general-symbols\proposal-r2.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\171-a-rank4-chart-frozen-general-symbols\payload-r2.bin
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\171-a-rank4-chart-frozen-general-symbols\appH-spliced-r2.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk171\ (my files this round: r2diff.py, splice171_r2.py, secA2.txt, factor-r2.out, make-r2.out, ops-ctrl-r2.out, ops-BC2-r2.out, cert-r2.out)

I wrote nothing outside `scratch/gk171/` and the out-of-repo certificate tree, which the kit removed. The exceptions are the generator re-runs (`relabel171_r2.py`, `derive171_r2.py`, `make171_r2.py`), which rewrote byte-identical artifacts in the proposal folder, with hashes confirmed above.
