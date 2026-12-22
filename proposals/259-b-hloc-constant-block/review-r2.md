VERDICT: ACCEPT | MILESTONE: M2 | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
I accept r2. All four required snippets, (a) to (d), are in the payload verbatim, and so is the optional (a′). I re-derived (a′) and it holds as worded. The F5 prose correction is right. Nothing else in the payload changed. The generator, quote-check, kit selftest, citecheck and certificate all pass, and both POST hashes match my own independent recompute.

## Source reading
- **Mode.** Digest plus targeted reads, together with the coverage carried forward from r1. This is not a literal full scan of the current tree (rule 4).
- **Pins, re-hashed this round.**
  - appH `d7bb58c25fa587bd7c9a46f5735d19cff76e58ee` (1,460,721 B) equals PRE.
  - bib `512f1c1d1c5cf7470142920e3db3db9e0f2f9619` (43,314 B) equals PRE.
  - The tree is unchanged since r1, so the r1 coverage still applies. That coverage was the certified 4-pass scan of `fc20cb3a…` plus my delta attestation (4 hunks read in full), and it discharged obligations 3(b) and 3(c).
  - The dirty state is the accepted, build-verified items 252-258 awaiting the author's commit.
- **Targeted reads this round.**
  - appH L2806-2816: the three readings of ρ_D. The phrase "the transition matrix of \(\Psi_-\) and \(\Psi_+\)" is present verbatim, so the back-reference "of that paragraph" in (a′) resolves.
  - review-r1.md and proposal-r2.md, both in full.
- **Unreadable files:** none.

## Claim under review
- **Problem B ledger label, verbatim and unchanged:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Original target.** Derive fixed-volume tensor-block stationarity, δS_D = 0, from the microscopic dynamics.
- **Package claims (unchanged mathematics from r1):**
  - H_loc at the constant block through s^{-1/2};
  - the order-Λ_UV kink functional;
  - the small-ball obstruction, now scoped to the doubled readings R1 and R2 (data of one half-space glued to its P-image or to its chart reflection);
  - the absence of the term from the mean and, at first order, from the transition-matrix replica R3;
  - the FU-1 re-tier.

## Checks performed
**r1 → r2 delta.** I ran `git diff --no-index --word-diff` on `payload_src_r1.tex` and `payload_src_r2.tex`. The only word changes are:
- **(d)** ", the extrinsic curvature being half the normal derivative of the induced metric," — verbatim.
- **(a)** "balls, for the readings of the paragraph on locality of the \(\LUV^2\) term with the doubled data of one half-space," — verbatim.
- **(a′)** The three-sentence block, after "…absent from the mean over the two states." — verbatim.
- **(b)** The scope sentence replaced by snippet (b) — verbatim.
- Everything else is reflow only.

**E2.** I typed NEW from the proposal text with snippet (c) applied. It hashes to `0531c420…` (482 B), which matches the pack. OLD is `747a9571…` (153 B).

**Re-derivation of (a′).**
- **Decomposition.** Let f be the actual data. The doubled data are f_− = f on H_− and P\*f on H_+, and f_+ is the reverse. Their mean is m = (f + P\*f)/2, so f − m = (f − P\*f)/2. This difference is odd under P, and it is smooth wherever f is.
- **Isometry.** P fixes Π pointwise and maps D to itself. In the cut-and-glue construction (sheet k on the − side glued to sheet k+1 on the + side), P swaps the sides, so it lifts as the sheet relabelling k → −k. At the constant block P preserves G, so the lift is an isometry of M_n and T_n is invariant under it.
- **Cancellation.** The first-order functional L is therefore P-invariant, which gives L(f − m) = −L(f − m) = 0. Linearity then gives L(f) = L(m) = ½(L(f_−) + L(f_+)).
- **Mean.** The order-Λ_UV term is odd under f_− ↔ f_+ because k and κ_σ flip sign, so it vanishes in the mean. The numerical SMO control of r1 (coefficient [−0, −0, −0, −0]) supports this.
- **Wording.** The sentence claims first order only. It makes no entropy or state-selection claim.

**Sign convention (F4).** On H_−, u¹ < 0, so the metric is G − 2u¹k and ∂_{u¹}g = −2k. With K = ½∂_n g this gives K = −k for the normal pointing into H_+. That is consistent with the text.

**Tooling (all re-run by me).**

| Run | Result |
|---|---|
| Generator `gen_payload_259_r2.py` | rc = 0. Output identical to `gen_output_r2.txt` (CR-normalised). 58 FIRED, 0 DEAD. POST equal by slicing. Label, Status, Priority and Completion counts unchanged (17/11/11/11). Regenerated artifacts are byte-identical. |
| `check_quoted_259_r2.py` | QUOTE-CHECK ALL OK; CTRL1-3 FIRED. |
| `payload_kit selftest` | SELFTEST PASS (23 controls). |
| `citecheck` on `namcg-spliced-r2.bib` | `MazzeoVertman2012 VERIFIED doi ok; arxiv ok`. The key is absent from PRE. |
| `cert` (out of repo, both spliced files) | rc = [0,0,0,0]; 0 undefined, 0 multiply defined; bibtex 0 warnings; Overfull total 0 (> 2 pt: 0); 609 pp; diff-check control FIRED; CERT PASS. |

**My own POST recompute** (script `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\post259r2.py`):
- Anchor count 1. E2 OLD count 1.
- INS `954b1e50…`: 9,590 B, 111 CRLF, 0 bare LF, no BOM, ASCII only. It ends with CRLF CRLF and the anchor is preceded by a blank line.
- appH POST `dbfa6d127e668d5bc656860e80401b7c79dd1d72`, 1,470,640 B, 0 bare LF.
- bib POST `184f5bf78fc2629cce5652ed874ceb6d59ee7423`, 43,674 B, 0 bare LF.

**Hygiene.**
- There is exactly one status sentence: "Problem~B remains open and PROGRAMME CONDITIONAL."
- There is no process language and no label text.
- `git status` was unchanged after my runs.

## Findings
- **F1 to F4:** resolved, verbatim.
- **F5:** resolved. R2.1 limits Mazzeo-Vertman to existence and exponents, and claim 4 is reclassified as derived from localisation plus dilation.
- **F6:** record only, nothing to do.
- **New findings:** none.

## Scope of what is established
- **Derived within the class.** H_loc at the constant block through s^{-1/2}:
  - existence of the expansion is imported from MV Thm 4.2;
  - the values C_0, G_0 = 0 and C_1 = 0 are derived through localisation and the frozen-model parametrix at zeroth and first order.
- **Established.**
  - The cone moments and the kink functional.
  - First order only: the order-Λ_UV term is absent from the mean of the two states and from the R3 transition-matrix replica.
- **Programme conditional.**
  - The S_D|_Λ_UV formula.
  - The small-ball obstruction for R1 and R2. Its bounded class is: constant block, first order, bosonic with n_D = 0, Euclidean section, constant proper-time limits, commutative-cone continuation, chart slice x² = 0, doubled data of one half-space, small balls.
- **Problem B** stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.
- **Milestone: M2, re-confirmed.** It is a bounded closure, within the class above, of the R1/R2 route to small-ball fixed-volume stationarity at order Λ_UV. The route stays open through R3 and the mean.
  - Not M1: H_Λ, the ass:EE identification and the E/F gates all remain.
  - Not M3: no integrated sentence is falsified.
- **Ranked relaxations (unchanged from r1):**
  1. h1, the R3 or mean reading. Still needed: show the vacuum selects it, or that its replica quantity is the entropy of ass:EE or bounds it.
  2. h3, the Lorentzian reading (gated on Problem E).
  3. h6, a preparing slice.
  4. h2 and h4, second order and Dirac fields.
  5. h5, ρ-dependent limits.

  The next positive target is H_loc for smooth data perturbed at first order.

## Recommended disposition
Integrate as-is. Instructions for the integrator:

1. **`chapters/appH-microscopic-proofs.tex`**
   - Verify PRE `d7bb58c25fa587bd7c9a46f5735d19cff76e58ee`, 1,460,721 B.
   - **Insert.** Put the bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\259-b-hloc-constant-block\payload_r2_crlf.tex` (sha1 `954b1e500e191e70a82f5a111e970f8da3f23eb8`, 9,590 B) immediately before the unique line `\paragraph{The interface-deformed cone operator (model classification; not closure).}` (count 1, PRE L3015). Use replace(anchor, payload + anchor).
   - **E2 replace-once.** OLD is the 153 B line (sha1 `747a9571d206c163b2741045a7caf04c55ea1390`) beginning "The relative heat trace is then a sum of terms…~\cite{Solodukhin2011}." It occurs once. NEW is the 482 B text in proposal-r2.md §E2 "New" (sha1 `0531c420711912ddd36075a9b085e3426ab431c3`). The generator source (`gen_payload_259_r2.py`) holds the same bytes.
   - Verify POST `dbfa6d127e668d5bc656860e80401b7c79dd1d72`, 1,470,640 B. The payload should sit at POST L3015-3125, the anchor at L3126, and E2 at L4059.
2. **`bib/namcg.bib`**
   - Verify PRE `512f1c1d1c5cf7470142920e3db3db9e0f2f9619`, 43,314 B.
   - Append CRLF, then the bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\259-b-hloc-constant-block\bib-insert-r1-crlf.bib` (sha1 `bc3e87c4ab468701cd6821d657f971ea6a94ae87`, 358 B).
   - Verify POST `184f5bf78fc2629cce5652ed874ceb6d59ee7423`, 43,674 B.
3. **Shortcut and build.** Equivalently, copy `appH-spliced-r2.tex` and `namcg-spliced-r2.bib` from the proposal folder, after confirming that both PRE hashes are still live. Then run `python scripts/build_check.py` and refresh the digest.

## Corrected snippet
None required.
