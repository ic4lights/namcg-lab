VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
All four findings from review-r1 are fixed with the exact wording I asked for, and nothing else in the payload changed. The splice, certificate and POST hashes reproduce independently, so the paragraph can be integrated as a parametrix-tier, conditional record that leaves Problem B open.

## Source reading
- **Mode:** digest plus targeted reads. This is not a full scan.
- **Full-scan triggers, re-confirmed:**
  - 3(a) does not apply: ordinal 175 is not a rotation item.
  - 3(b) does not apply: I assign no milestone.
  - 3(c) does not apply: the r2 payload is still one added conditional paragraph. It edits no definition, assumption, scope, status or existing sentence. The only label it newly uses is `ass:dictionary`, and it only cites it.
- **Pins, re-hashed live:**
  - appH `dbfa6d127e668d5bc656860e80401b7c79dd1d72` (1,470,640 B), which equals PRE;
  - bib `184f5bf78fc2629cce5652ed874ceb6d59ee7423`, unchanged by this package.
- **Tree state:** dirty with the accepted items 252-259. I read it directly. My runs left `git status` and appH unchanged.
- **Read this round:**
  - `review-r1.md` and `proposal-r2.md` in full;
  - the r2 payload block;
  - the `ass:dictionary` definition (ch03 L346, via grep).
- **Not re-read:** the r1 targeted reads (appH L2196-2240, L2705-3129, L4040-4075 and L4235-4252; ch17 L650-712). The tree is byte-identical to r1's PRE, so they still apply.
- **Unreadable files:** none.

## Claim under review
- **Problem B, verbatim:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Original target:** derive fixed-volume tensor-block stationarity from the microscopic dynamics, without ass:EE or ass:dictionary.
- **r2 claim:** at first order about the constant block, the coefficients of item 257's local expansion are obtained through order s^{-1/2}, at the parametrix level:
  - the s^{-1} coefficient is tr I · m_0 · δA_G/4π for every reading;
  - there is no s^{-1/2} term for data smooth across Π;
  - kinked doubled data give item 259's functional.
- **Constant-ρ scalar and ghost operators:** at any amplitude, with data on the cover smooth across Π, the MV expansion exists with C_0 = m_0 A_G/4π, G_0 = 0 and C_1 = 0.
- **Consequence:** of item 257's two hypotheses for item 256's small-ball equivalence, only H_Λ remains, once the parametrix remainder is bounded. This stays under ass:dictionary, ass:emergent-op and ass:lorentzian.

## Checks performed
1. **Only the listed changes, r1 to r2.** I ran a whitespace-tokenised diff of `payload_src_r1.tex` against `payload_src_r2.tex`. Every changed token falls inside the text of snippets A, B (both places), C or D. No other word changed, so the reflow is whitespace-only.
2. **Snippets present verbatim.** My own script (scratchpad `gk260r2.py`) did a whitespace-normalised count on the r2 source:
   - A, B1, B2, C and D each occur exactly once.
   - Withdrawn r1 wordings occur 0 times: "For such smooth \(G\)", "for smooth \(G\)", "joint spectrum", "is derived through" and "this holds for every reading". (My broad pattern "enter at order s^0, E" matched once, inside snippet D itself, which is correct.)
   - `ass:dictionary` is defined at ch03-matrix-action.tex L346, and the certificate shows 0 undefined references.
3. **Proposal text matches the findings.**
   - The Consequence, Tier, claims 3-8, fork item 6 and Remaining open step now state the F1 tier: coefficients at parametrix level, no existence or remainder at first order, "once the remainder … is bounded".
   - They state the F3 dependence: ass:dictionary for the chart region, and A gates the DERIVED label.
   - Claims 5-6 and §5 carry the F2 scope, and claim 3 carries the F4 κ_σ caveat.
   - The "must not be asserted" list is consistent with the payload.
4. **Mathematics unchanged; central contraction re-checked.**
   - −s[(−tr_∥g + 2w)m_0/(8πs²) + w·∂_s(m_0/4πs)] = m_0 tr_∥g/(8πs) = m_0 δA_G/(4πs) per unit area.
   - The q_n = 0, parity and MV hypothesis checks of r1 carry over unchanged, since the word diff shows no mathematical edit.
5. **Generator.** `gen_payload_260_r2.py` gave rc = 0, with output byte-identical to `gen_output_r2.txt`:
   - 17 XCTRL-FIRED, 0 DEAD;
   - POST independently equal;
   - label, Status, Priority and Completion counts unchanged (17/11/11/11).
   - The regenerated `payload_r2_crlf.tex` and `appH-spliced-r2.tex` keep their pinned hashes.
6. **`check_quoted_260_r2.py`.** QUOTE-CHECK ALL OK. CTRL2 fired, and CTRL3 found no decimals in the payload.
7. **`payload_kit selftest`.** SELFTEST PASS, 23 controls.
8. **My own POST recompute (plain slicing).**
   - Anchor count 1, at a line start, preceded by `\r\n\r\n`.
   - INS `9f35d138f1047579a7e900541e88ce900fbbd4a7`, 8,271 B, 93 CRLF, 0 bare LF, 0 bare CR, ASCII only, no BOM, 391 backslashes, ending in a blank line. It equals the source converted LF to CRLF plus the kit's trailing blank CRLF, the same convention as r1.
   - POST `4da99e2b7bcf311439c8d0853b28e1a3f3f15f12`, 1,478,911 B, equal to `appH-spliced-r2.tex`.
9. **Certificate (out of repo, scratchpad `cert260r2`).**
   - rc = [0,0,0,0]; 0 undefined, 0 multiply defined; bibtex 0 warnings.
   - Overfull total 0 (> 2 pt: 0); 611 pp.
   - The diff-check control FIRED. CERT PASS.
10. **Hygiene.**
    - There is exactly one status sentence: "Problem~B remains open and PROGRAMME CONDITIONAL."
    - No label is created or changed, there is no closure claim and no process language.
    - Two source lines exceed 118 characters (the `\paragraph` line and one display line). Both are unchanged from r1 and give no Overfull box.
11. **Citations.** No new BibTeX entry, so citecheck is not required. `MazzeoVertman2012` was already verified in review 259.

## Findings
**r1 findings, re-verified against r2:**
- **F1 (major): resolved.** Snippet A appears verbatim, the "is derived through" wording is gone, and the proposal tier matches.
- **F2 (major): resolved.** Snippet B appears in both places, and claims 5-6 and §5 are scoped to data on the cover smooth across Π.
- **F3 (major): resolved.** Snippet C appears verbatim, `ass:dictionary` resolves, and the Consequence and claim 8 list it.
- **F4 (minor): resolved.** Snippet D appears verbatim, and claim 3 carries the κ_σ caveat.

**New findings:** none.

## Scope of what is established
**Established (exact):**
- the first-variation formula, which also holds for Lipschitz coefficients;
- the connection drops out at first order;
- q_n = 0 and the frozen moments;
- the s^{-1} contraction m_0 δA_G/4π.

**Derived within the class, at the parametrix level:**
- the first-order s^{-1} coefficient for every reading;
- C_1′ = 0 for data smooth across Π;
- the kink term is item 259's functional.

No existence or remainder bound is given at first order.

**At item 259's tier (MV existence plus parametrix values):** constant ρ, scalar and ghost operators, any amplitude, data on the cover smooth across Π.

**PROGRAMME CONDITIONAL:**
- δS_D|_{Λ²};
- item 256's small-ball equivalence. This now rests on H_Λ and the parametrix remainder, plus ass:dictionary (so Problem A gates DERIVED), ass:emergent-op and ass:lorentzian.

**Still open:**
- the identification with ass:EE (E-gated);
- the coefficient value (F-gated);
- tensor-block stationarity itself.

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.

**Milestone and flags:** none. This is a sub-lemma under assumed premises, not M1, M2 or M3, and not a breakthrough.

**Open relaxations, ranked as in r1:**
1. H_Λ from the matrix algebra. Any ρ-only regulator keeps the first-order equivalence, because the Λ² coefficient is exactly δA_G.
2. A remainder bound for the density parametrix, now an explicit premise of the headline.
3. Reading selection: R3 or the mean versus R1/R2. The readings differ only at order Λ_UV.
4. A Jordan cut for perturbed or nonconstant Θ, which would remove the ass:dictionary dependence (touches Problem A).
5. The connection sector and nonconstant ρ beyond first order, second order, Dirac fields and Moyal corrections.

## Recommended disposition
Integrate as-is. Integrator instructions:
1. Verify PRE: `chapters/appH-microscopic-proofs.tex` has sha1 `dbfa6d127e668d5bc656860e80401b7c79dd1d72`, 1,470,640 B. If it differs, stop and re-anchor.
2. Verify that the anchor line `\paragraph{The interface-deformed cone operator (model classification; not closure).}` occurs exactly once (PRE L3126), at a line start and preceded by a blank line.
3. Insert the bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\260-b-hloc-perturbed-data\payload_r2_crlf.tex` immediately before the anchor line. That file has sha1 `9f35d138f1047579a7e900541e88ce900fbbd4a7`, 8,271 B, 93 CRLF. Do not use the r1 payload.
   - Equivalently, after confirming PRE, copy `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\260-b-hloc-perturbed-data\appH-spliced-r2.tex` over the file.
4. Verify POST: sha1 `4da99e2b7bcf311439c8d0853b28e1a3f3f15f12`, 1,478,911 B. The payload sits at POST L3126-3218 and the anchor at L3219.
5. Make no bib change and no other edit. Run `python scripts/build_check.py`.

## Corrected snippet
None required.
