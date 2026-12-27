VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
r3 applies the three review-r2 snippets exactly once each, verbatim, and changes nothing else. The hashes match the pins, and CERT PASS gives 678 pp with 0 Overfull >2pt, so G1 and G2 are closed.

## Source reading
Full scan: passes 1-5 attested (scratch/gk298), 27 files carried forward from gk294 at identical hashes.
- In this round I re-hashed the live appH: 3bc5e5b6051d0c31bf5d5f2076e27388fffc354c / 1690206, which equals PRE.
- I read the changed lines in context in `payload_src_appH_r3.tex` and in the spliced POST at L2590-3950.
- No files were unreadable. The tree is dirty only because items 209-211 are integrated but not yet committed, which is expected.

## Claim under review
- **Claim.** Unchanged from r2: slice, momenta and state on the range of P_ω at first order. Part (i) holds exactly. Part (ii) is the exact quasi-free split for b₂ = 0. Part (iii) is the support obstruction and P-inertness under (H) and the stated hypotheses.
- **Target.** This is a route-(b) sub-step toward the Problem A item of sec:ch17-done. Problem A, verbatim from the ledger: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Checks performed (all verified directly)
1. **Diff r2 to r3.** I ran my own `diff` and a Python reconstruction.
   - Each old string occurs once in r2, and each new string occurs once in r3.
   - Applying exactly snippets 1-3 to r2 reproduces r3 byte-for-byte (`reconstructed==r3: True`). No other line differs.
   - Source r3 is a4ea85f0…/8821.
   - In r3, `\sigma` occurs only at offsets 2881, 3032 and 3592. All three are the symplectic form in (ii): its definition, "preserves σ", and "changes σ at first order".
   - `\gamma` occurs only as the graph function, at the transported slice and at γ=−(θ₀∂G)² with the new component qualifier.
   - `\gamma` does not appear anywhere else in POST L2590-3950.
   - The heading now reads "The Euclidean time and the cut."
2. **Generator and selftest.**
   - `make_payload_r3.py` runs, and every CTRL fires.
   - Backslashes: 588 + 4 = 592 in both source and payload.
   - Verify packs re-pinned: 46/0 and 79/0 (off-default).
   - `payload_kit.py selftest` gives SELFTEST PASS with 23 controls.
   - The generator writes only inside the proposal folder.
3. **Independent splice.**
   - PRE: 3bc5e5b6…/1690206.
   - Full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:` occurs once (count 1), at PRE L2855.
   - INS: 17e85c7215dcde06cd35acd2b29c80aefe747e91 / 8871. It is all CRLF, with 0 bare LF and 0 lone CR. It ends `\r\n\r\n`, and the preceding text (the 211 closer) ends `\r\n\r\n`.
   - POST, computed by slicing: 29d16eeef5a06d545306fbe46fc1fc2608a08d5a / 1699077. This is byte-identical to `appH-microscopic-proofs-spliced-r3.tex`.
4. **Certificate.** I re-ran it out of repo in my scratchpad.
   - rc=[0,0,0,0], with 0 undefined citations or references and 0 multiply-defined labels.
   - Overfull: 0 in total, 0 above 2pt.
   - 678 pages. Both probes appear once.
   - git diff --check is clean, and its control fires.
   - CERT PASS. Afterwards `git status` shows no new changes in chapters/.

## Findings
None. G1 (σ used for two things) and G2 ("Euclidean" qualifier) are resolved as specified.

## Scope of what is established
Unchanged from review-r2: exact (i) and (ii) for b₂ = 0, the (iii) obstruction within class (H), and conditional P-inertness and L_UV² under B's open hypotheses.
- Still open: the state ω_ε, R_b for b₂ ≠ 0, the tangency points, several modes and higher orders, the centre and gauge-invariant subalgebra, diamonds without ass:emergent-op, and the dictionary.
- Problem A stays OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL.
- No label change, breakthrough or milestone.
- Emergence is intact.
- The ranked relaxations 1-5 in review-r2 still stand. The first is the cover-lift prescription for R_b, i.e. the frozen-cone transfer.

## Recommended disposition
Integrate as-is.

**Integrator instructions**
1. Re-hash `chapters/appH-microscopic-proofs.tex`. It must equal 3bc5e5b6051d0c31bf5d5f2076e27388fffc354c / 1690206. If not, stop and re-anchor.
2. Assert that the anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:` occurs exactly once.
3. Splice the bytes of `proposals/298-a-pomega-slice-momenta-state/payload_appH_r3.crlf.tex` (17e85c72…/8871) immediately before the anchor, using replace(anchor, payload+anchor, 1). Equivalently, copy in the certified `appH-microscopic-proofs-spliced-r3.tex`.
4. Assert POST is 29d16eeef5a06d545306fbe46fc1fc2608a08d5a / 1699077, CRLF, with no BOM.
5. Run `python scripts/build_check.py`. Expect 0 undefined or multiply-defined references and 0 Overfull >2pt, then the PDF restore and diff --check. Then refresh the digest.
6. Do not edit any other file in chapters/ or bib/.

**Ledger wording (ordinal 212)**
"212 - 298-a-pomega-slice-momenta-state (r3, gatekeeper ACCEPT). appH Problem A ledger section: new paragraph before Problem A 'Missing step.' (POST L2855-2903). It covers the slice, canonical momenta and state on the range of P_ω at first order.
- (i) Exact line identities and the commuting criterion ζ² = b₂r_b.
- (ii) For b₂ = 0: the exact quasi-free (CCR) construction on Π and the exact split into a state part and a cut part.
- (iii) For b₂ ≠ 0: a support obstruction within class (H), and P-inertness of the flow part conditional on differentiable replica data, the cover-integral prescription and B's open hypotheses.

PRE 3bc5e5b6…/1690206, INS 17e85c72…/8871, POST 29d16eee…/1699077. CERT PASS, 678 pp, 0 Overfull >2pt. Full scan: passes 1-5 (scratch/gk298).

Problem A remains OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL. No label change and no milestone.

Batched follow-ups (non-blocking): see items 1-10 of 'Batched follow-ups for the ledger' in proposals/298-a-pomega-slice-momenta-state/review-r2.md. Item 6 (ch17 L691-693 gating wording) is for author review. appH line numbers after PRE L2855 shift by +49.

Open avenues: review-r2 relaxations 1-5, with the cover-lift prescription for R_b (frozen-cone transfer) first."

## Corrected snippet
None needed.

Relevant files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\298-a-pomega-slice-momenta-state\payload_appH_r3.crlf.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\298-a-pomega-slice-momenta-state\appH-microscopic-proofs-spliced-r3.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\298-a-pomega-slice-momenta-state\review-r2.md
