ACCEPT WITH REQUIRED REVISIONS | none | none

VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict

The mathematics holds and the scripts reproduce. Two minor findings, m1 and m3, change the payload bytes. So r2 needs a regenerated payload, new PRE/POST pins and a new compile certificate before this can be a bare ACCEPT.

## Findings

Pass totals: 0 blocking, 0 major, 4 minor, 4 nits. Pass 1 (math, `out-gk133-math-journal.txt`) found m1–m4 and n1–n3. Pass 2 (reproduction, `out-gk133-repro-journal.txt`) found no blocking or major issues and adds n4.

1. **m1. Minor, required.**
   - **Location:** payload (iii), where M is first used ("\(\mathcal Q\) is not \(M\)"); M is used again in (v).
   - **Finding:** M is never defined in the payload. The same section's paragraph on Faddeev–Popov determinants uses M and det M(Φ) for the pointwise Lorentz ghost map, and (v) cites that paragraph in the very sentence that names "the supplied operator \(M\)". The two meanings of M collide.
   - **Smallest correction:** at first use, write "(iii)~\(\mathcal Q\) is not the ghost operator \(M\) specified in Section~\ref{sec:status-F}". This is the same pointer item 132 already uses (appH L1744). `sec:status-F` is defined once (appH L2008).

2. **m2. Minor, bookkeeping only; no payload change required.**
   - **Location:** appH L3242 (Problem F, Alternate-scope). It says the curvature-squared coefficients of the vector ghost "are not evaluated".
   - **Finding:** once spliced, Section D prints \(180\,a_2(M)=(-11,86,40)\) as a pointwise identity. This is not a logical contradiction: L3242 records its own truncation, and \(W_C\) and \(\delta_W\) also need other blocks and a fixed continuation. It is still inconsistent for a reader.
   - **Disposition:** the disjoint-chain rule makes deferral legitimate.
     - The orchestrator must record in the ledger and frontier that F.ghost-a2-curvature is partly supplied by the D-section value. It must also queue the L3242 clause as a pending wording update for the F package.
     - Optional (researcher's choice, no new physics): add a payload clause such as "these values are not used in the sector data of Section~\ref{sec:status-F}".

3. **m3. Minor, required.**
   - **Location:** the payload sentence before (i): "The following hold exactly and were checked in exact arithmetic on \(S^2\times\mathbb R^2\) in both signatures, on the flat-sliced Friedmann background and on Kasner."
   - **Finding:** the sentence claims more uniform coverage than exists:
     - (iii) is a pointwise identity on random algebraic curvature tensors, and is qualified later in the text.
     - (iv) has no script; it is a two-line structural argument, which pass 1 confirmed is correct.
     - (v) has no Euclidean run, and adds Schwarzschild.
   - **Smallest correction:** "(i) and (ii) hold exactly and were checked in exact arithmetic on …". Leave (iii) and (v) with their own coverage clauses, which are already present, and leave (iv) as an argument.

4. **m4. Minor, borderline nit; recommended.**
   - **Location:** payload (ii), "the vector block of the preceding paragraph is not an invariant subspace".
   - **Finding:** item 132's block is \(\mathcal A\cdot\mathbb D\) with bare frame derivations on the base, not the horizontal field \(\xi^a\mathbb D_a\) on \(Z\).
   - **Smallest correction:** "the bundle counterpart \(\xi^a\mathbb D_a\) of the vector block of the preceding paragraph is not an invariant subspace". If it is not adopted, r2 must say why.

5. **n1. Nit, optional.** The payload's \(\mathcal Q=\sum\eta^{aa}[\mathbb D_a,[\mathbb D_a,\cdot]]\) equals minus L1624's \([\hat X^a,[\hat X_a,\cdot]]\) with \(\hat X=\mathrm i\mathbb D\). The sign does not affect determinants or weights. Optional: add "(up to the sign of \(\hat X_a=\mathrm i\mathbb D_a\))", as L1742 does.

6. **n2. Nit, no action.** The item-132 and item-133 paragraphs each end with a similar scoped status clause. The section already has precedent for this (L1636, L1742), and CLAUDE.md requires each conditional paragraph to carry its own scoped closer. Acceptable.

7. **n3. Nit, bookkeeping; required in r2 proposal text only.** The "Reproduction status" section says the Euclidean 133C run was "still running at submission". It has finished, 12/12 PASS, and I reproduced it identically. Update the note. The 133A and 133E generic-frame runs were still incomplete when I checked (`out-133A-generic.txt` empty; `out-133E-generic.txt` with 1 PASS line). The payload correctly does not rely on them; record whatever state they reach.

8. **n4. Nit (from pass 2), optional.** `out-133D-S2.txt` still ends with the pre-fix traceback. The current script passes 6/6 on S² × R² in one run. Regenerate the file so it matches. 133D is evidence kept in the proposal folder only and is not in the payload.

## Required for r2

- [ ] Apply m1, the `sec:status-F` pointer at the first use of M.
- [ ] Apply m3, narrowing the coverage sentence to (i) and (ii).
- [ ] Apply m4, or state why it is declined.
- [ ] Optionally apply the m2 clause, n1, and n4.
- [ ] Regenerate `payload-133.tex` through `gen_payload_133.py`, with all 7 injected controls firing (GUARD-FIRED). Report the new payload sha1, byte count, CRLF-only, no BOM, ASCII-only, and that it ends with CRLF CRLF.
- [ ] Re-pin PRE against the live appH at r2 time. It is currently `0e873a20772ebb26557995e7197096466e6d1934` (890522 B). If another integration has moved the tree, re-pin and recheck the anchor.
- [ ] Confirm the anchor `\section{Problem E: signature}` still occurs exactly once.
- [ ] Report the new POST sha1 and size from the canonical splice `replace(anchor, payload+anchor, 1)`. The delta must equal the payload size.
- [ ] Produce a new compile certificate on the r2 bytes with `run_cert_133.py`, writing outside the repo. It must show: two pdflatex passes with rc 0 on both the control tree and the spliced tree; no Overfull \hbox above 2pt (baseline is 1 box at 1.22pt); 0 undefined and 0 multiply-defined references; the page delta; and the probe hit. The existing `cert-133.txt` certifies the superseded r1 bytes only. That certificate is deferred to r2 and was not rebuilt in this review.
- [ ] Update the proposal's reproduction status for n3 (and n4 if applied).
- [ ] Orchestrator: m2 ledger and frontier entries, plus the frontier entries D.ghost-derived-sR (decided in this class, s_R = −1) and D.ghost-order0-completion (decided negative in this class).

## Classification of claims

Problem D label as printed in the ledger: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope result: D2, imposed local Lorentz symmetry, supports only a scope-limited Presentation-B model; D remains OPEN and the matrix-derived criterion is unmet." The payload's closing sentence matches it. No label change is proposed or warranted.

Classes used below: (a) established within the class; (b) conditional result; (c) unresolved step.

- **(i) The curvature sign is s_R = −1 on the frame-bundle realisation.** (a). It is the first-order equivariant class at N = ∞, unitary, on a supplied background. Re-derived by hand. Reproduced on S² × R² (both signatures), flat Friedmann and Kasner, and at a moved point on S² × R². The tooth that rejects s_R = +1 bites.
- **(ii) \(\mathcal Q\) is the Bochner Laplacian of ∇ + C, with E = 0 and curvature valued in two-forms only; the bare vector block is not invariant.** (a). Re-derived. Reproduced. The mutation of the +2∇·λ coefficient fails, as it should.
- **(iii) \(\mathcal Q\neq M\), and the heat-kernel table.** (a), as pointwise algebraic identities. The continuation to Lorentzian signature is formal and stated as such. The 180 a₂ triples did not change under a new random seed. Flipping the sign of M's endomorphism gives (−11, 86, −20) and breaks the a₁ equality, so the +40 entry and the a₁ statement are pinned.
- **(iv) The order-zero completion leaves det \(\mathcal Q\) unchanged.** (a). This is a bounded no-go within the class. It is a structural argument and has no script.
- **(v) In the gauge h_[ac] = 0 plus harmonic gauge, det FP = det(M/2) × const, and the S-valued component is a pointwise Lorentz ghost.** (b). It is established within the class plus the chosen gauge. Reproduced on four Lorentzian backgrounds, including Schwarzschild, and on an off-default Friedmann background (A = 2 + t³/3). Mutating the de Donder trace coefficient breaks it. This is the standard symmetric-vierbein plus de Donder structure. The only new content is that the class's matrix gauge transformations realise it, and the payload does not claim novelty.
- **Not established (c):**
  - The class is selected by the matrix integral.
  - The class reproduces Presentation B (L1636).
  - The supplied ghost of the locked block is derived.
  - Assumptions ass:frame-lock, ass:nondeg and ass:local-lorentz are discharged.
  - SO(3,1) and the frame arise from the matrix dynamics.
- **Section 6 fluctuation data (tr K = 11R, a₁ = −44R/3, N₀ = 22, A₁ = −55R/3).** Evidence kept in the proposal folder only, correctly excluded from the payload. I reproduced D1–D4 on S² × R² only. Extraction for the (h, w) sector was not run.

Significance: a bounded but consequential sub-lemma for the D1 ghost specification. It also settles two child edges within the class. It is not a BREAKTHROUGH: it rests on three underived premises (the class is not selected, the background is supplied, and there is no bridge to Presentation B). No milestone trigger fires. Emergence is unaffected: the background is data of the class, as in L1616–1636, and no metric is made fundamental.

## Open avenues

Ranked derivation-first. These are the relaxations and next steps that could still favour the infrared or full-GR derivation.

1. **Gauge-fixed fluctuation operator of the class in the symmetric-frame plus harmonic gauge, then the one-loop sector sum with the class-derived ghost.** The ghost is M plus the pointwise Lorentz ghost. This would supply class-level F inputs (N₀, A_{1,R}, a₂) that F's Alternate-scope data at L3242 consumes, with the M weight −2. It also resolves m2 for real. Most promising.
2. **Background-gauge one-loop sum of the class.** Finish the (h, w) extraction in Section 6, then a₂ of the fluctuation operator. Then run an on-shell (Ricci-flat) test that avenues 1 and 2 agree, i.e. gauge independence.
3. **Bridge from the class to Presentation B (L1636).** This is the hypothesis whose relaxation would carry (v) to the supplied ghost of the locked block. It is gated on D1, so it is the most upstream step.
4. **Ghost modes of End(H) that are non-equivariant, higher-order or bilocal, with a regulated trace.** This relaxes the "S-invariant first-order ghosts only" hypothesis of (ii)–(v).
5. **Background torsion T ≠ 0 (the torsion modes at L1632).** This relaxes the Levi-Civita-data hypothesis.
6. **Lowest priority, expected to reproduce the same no-go:** non-unitary S at finite N.

## Scan statement

Digest + targeted reads; no full scan. The payload changes no definition, assumption, scope or status passage, so protocol 3(c) does not apply. Pass 1 confirmed this, and this is not a 5th-item or milestone verdict.

- **Passes:** pass 1 (math) is recorded in `out-gk133-math-journal.txt`. Pass 2 (reproduction) is recorded in `out-gk133-repro-journal.txt`, which ends with `REPRO-PASS: complete`. I wrote no other repository file. Outputs went to `%TEMP%\gk133repro`, outside the repo, with no `__pycache__` created.
- **Hashes:** the live appH sha1 `0e873a20…` equals PRE. The anchor occurs once. The payload sha1 `0a102925…` (6324 B) is CRLF-only, has no BOM, is ASCII-only and has no trailing whitespace. The canonical splice gives POST `9f171930e3ef7a8cdbce335fffd83eb493334bf3` (896846 B), identical to `appH-spliced-133.tex`. All referenced labels and `sec:status-F` are defined once.
- **Script re-runs:** every run on the backgrounds the payload names (133A S2/euclid/FLRW/Kasner, 133B, 133C ghost, 133E S2/FLRW/Kasner/Schw) reproduced the stored out-files byte-identically after stripping CRs. 133D S2 passes 6/6 (see n4).
- **Off-default runs:** 3 runs with changed seed, point or background all pass.
- **Mutations:** 3 mutations, all of which correctly fail.
- **Skipped:** generic-frame runs were skipped as instructed, and the researcher's background process was left alone.
- **Compile certificate:** deferred to r2.

Relevant paths:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\133-d-ghost-s-component\proposal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\133-d-ghost-s-component\payload-133.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\133-d-ghost-s-component\out-gk133-math-journal.txt`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\133-d-ghost-s-component\out-gk133-repro-journal.txt`
- `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex`
