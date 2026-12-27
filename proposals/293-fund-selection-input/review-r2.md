VERDICT: ACCEPT | MILESTONE: M5 | FLAGS: AUTHOR-DECISION | PROGRESS: improving | OPEN: 0/0

## Verdict
Every required r1 finding (M1, M2 and the ten required minors) is fixed. Both deviations from my snippets are correct; deviation (b) fixes a defect in my own R5. I re-derived the changed claims, the pack and cert reproduce, and both POSTs reproduce independently. The text is ready for the author's structural decision (M5).

## Source reading
**Digest + targeted reads, with the r1 full scan carried forward.**
- I re-hashed all 30 entries of `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk293\manifest-sha1.txt` by raw-byte SHA-1 and byte count. All 30 match, and the manifest equals the current `chapters/**/*.tex` set, with nothing missing or extra. The five-part scan (`scan-attestation-1..5-of-5.md`) therefore stands for this round.
- Live PREs:
  - ch06 `36b2a4de6f2d7bc564d6a0f235b614c683673906` / 25740;
  - appH `475b4842d060c3327152dbbce90be1c8f381b57b` / 1648203.
  - Both are unchanged since r1.
- Targeted reads:
  - spliced ch06 L120-175;
  - spliced appH L2298-2301 (R6), L3455-3468 (O1), L3670-3680 (R7), L8936-8955 (O2);
  - live appH L2346-2379 (Faddeev–Popov paragraph; the F5 support at L2377-2378), L2416-2419 (item 205 notation) and L2527-2531 (the 0.85 / indicator sentence);
  - `diff_r1_r2.txt`, `make_payload_r2.py`, `verify_293_r2.py`.
- Ledger lines, unchanged from r1 and quoted verbatim there:
  - A: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
  - B: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."
  - G: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope results: …"
  - The payloads touch none of them.

## Claim under review
- **E1 (ch06, definition context of def:rhoD).** On nonconstant backgrounds, the projection that restricts the fluctuations is P_ω = 1_(1/2,∞)(ω(J)). Here ω(J)φ = ∫ ω̃(k) W_kφW_k on the Hilbert–Schmidt fluctuations, with W_k = e^{ik·X̂/2}. The hypotheses are: every k·X̂ self-adjoint, e^{ik·X̂} strongly continuous in k, and R a bounded open region. P_ω uses no selected tuple and no form, equals 1_R(J) when the J commute, and its ω-dependence is a declared choice.
- **E2 (appH, before A's Missing step).**
  - (i) Exact properties, including that R is bounded and open and that every bounded open R is realisable.
  - (ii) A change of tuple acts as A ↦ A − ∂G (square-integrable A, F = dA).
  - (iii) A first-order residual that no selection removes for F≠0, in the square-integrable class. Such X are not stationary in the Faddeev–Popov class. An exact plane-wave support formula holds.
- **Edits that keep the rest of the manuscript consistent:** R1b, R6, R7, plus the optional O1 and O2.
- **Original target:** A's Missing step and the ch17 A criterion (ass:dictionary derived). Problem A: `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.` The package claims progress on neither.

## Checks performed
**1. r1 findings, checked in context.**
- `diff_r1_r2.txt` contains exactly these edits and nothing else:
  - the E1 block;
  - the E2 opening and display;
  - (i): the norm line, the bounded-open clause, Ad_U, the affine c→p rename, and the non-commuting remark;
  - (ii): R3;
  - (iii): D_ω with τ, the renames, R4 with F5, the ζ renames, and the support sentence;
  - the closer: R5 plus the renames.
- I confirmed each edit against my snippets:
  - **M1:** R1 and R2 are verbatim, apart from deviation (a).
  - **M2:** R3 and R4 are verbatim.
  - **F2:** F = dA.
  - **F3:** s→τ. Item 203's `(\mathcal J-\mathcal M)_s` is correctly kept.
  - **P2-3:** n→m, c→p, c→ζ.
  - **P4-4, P5-3:** f→ω, hat→tilde. Item 205's `\mathcal M_f` and `\mathcal J_f` are kept as notation of that paragraph.
  - **P5-1:** "the projection that restricts the fluctuations".
  - **P5-4:** R1b, both replacements, verified in spliced ch06 L165-167.
  - **P2-4:** R5.
  - **F1:** R6 at L2300.
  - **P2-1:** R7 at L3620 (spliced L3676).
- The generator's reverse-diff check recovers the r1 sources byte for byte.

**2. Deviations from my snippets.**
- **(a) "the projection" inserted before the display.** This is correct. Without it, my R1 leaves the main clause with no subject. The display now reads as the subject of "needs no selected tuple".
- **(b) "ω Weyl-quantised with the coordinate matrices".** This is correct, and it fixes my snippet.
  - Appendix H L2418 defines `\mathcal J_f` as the Jordan operator of a symbol in the Weyl calculus of the Darboux tuple x. Read in E2, which keeps that notation, my "Weyl-quantised indicator" would mean the calculus of x, which needs a selected tuple. The example would then be false as an example of a selection-free cut.
  - The new object is ω_W(X) = ∫ ω̃(k) e^{ik·X} d^mk/(2π)^m, followed by its Jordan operator and the spectral projection. It needs X only, and it is bounded and self-adjoint for real ω with ω̃ ∈ L¹.
  - When the X commute, its eigenvalue on E_ab is (ω(a)+ω(b))/2, not ω((a+b)/2). So it does not reproduce 1_R(J), and R5's discriminating clause stays true.
  - Using ω rather than the indicator also avoids a non-integrable Fourier transform.
  - My numerical check (scratchpad): self-adjoint to 4.5e-16 and Ad_U-covariant to 3.3e-16 for non-commuting X. For commuting X it differs from 1_R(J) on 16 of 36 basis elements. It is therefore a genuine selection-free cut distinct from P_ω, stated correctly.

**3. Optional items.**
- **F5.** Appendix H L2377-2378 says that in the class of (ii) of the Darboux-tuple paragraph, at first order on the Euclidean section, the only square-integrable solution is F = 0, and that for F≠0 the Gaussian integral is taken off shell. F5's "in the class of the paragraph on the Faddeev–Popov structure such X are not stationary" is a faithful echo, scoped to that class. E2 is on the Euclidean section and at first order in (iii). Correct.
- **O1 (spliced L3464).** "the Weyl functional calculus of Section~\ref{sec:ch6-modular} needs no such data but does not construct \(\mathcal A^J_D\)". Both halves are true under E1. The label is verified, and the placement at the end of B's nonconstant clause is right.
- **O2 (spliced L8945-8947).** This sits inside G's exit (i) parenthetical, where "that section" refers to sec:ch6-modular, which is correct. The text is true under E1. The domain hypothesis is deferred to that section, which is acceptable for an echo.
  - Nit, not required: "the cut function" is not a term ch06 uses; ch06 calls ω "a real function".

**4. Re-derivations.**
- **Bounded-region clause.**
  - ω̃ ∈ L¹ implies ω ∈ C₀ (Riemann–Lebesgue). So {ω > ½} is open by continuity and bounded because |ω| < ½ off a compact set.
  - Conversely, for a bounded open R:
    - take h ≥ 0 smooth with {h > 0} = R (every closed set is the zero set of a smooth function);
    - take ψ ∈ C_c^∞ with ψ = 1 on R̄ and 0 ≤ ψ ≤ 1;
    - set ω = (½+h)ψ.
  - Then ω ∈ C_c^∞, so ω̃ ∈ L¹. On R, ω = ½+h > ½. Off R, ω = ψ/2 ≤ ½. Hence {ω > ½} = R.
  - With the joint calculus and continuous bounded ω, 1_(1/2,∞)(ω(J)) = 1_{ω>½}(J) = 1_R(J). Verified.
- **Hypotheses in R1/R2.**
  - For unitary W, φ ↦ WφW is unitary on HS, with adjoint φ ↦ W*φW*.
  - If k ↦ W_k is strongly continuous, then k ↦ W_kφW_k is HS-norm continuous for HS φ: approximate φ by finite rank and use uniform boundedness; the right factor follows by taking adjoints. So the Bochner integral is defined, ‖ω(J)‖ ≤ ‖ω̃‖₁/(2π)^m, and ω(J) is self-adjoint because ω̃(−k) = conj ω̃(k).
  - Strong continuity of e^{ik·X̂/2} is the same hypothesis as for e^{ik·X̂}, after rescaling k.
  - Defining the operator through W_k avoids needing a common domain for the J. Verified.
- **Square-integrability in R3/R4.**
  - With A and ∂G in L², the field g = θ₀(A−∂G) is in L² componentwise.
  - The multiplier factor cos(z/2)−1 has a null zero set for nondegenerate θ₀. So (J−M)_g = 0 forces g = 0, which gives A = ∂G and hence F = 0.
  - The r1 counterexample (affine A with constant F) is excluded by the stated class.
  - "X − x Hilbert–Schmidt" is equivalent to θ₀A ∈ L² (the Weyl symbol of an HS operator), so R3 matches the inherited class. Verified.
- **Unchanged identities.** C1, C3, C5, C7a and C7b were re-derived in r1. The renames do not alter them; I checked the τ and ζ substitutions token by token in the diff.

**5. Reproduction.**
- **`verify_293_r2.py` at default parameters** (run from the repo root with `python -u`): ALL PASS, rc 0. The line-by-line results match `verify_293_r2.out` (DEFAULT and OFF sets).
  - My first, buffered run timed out while it ran alongside the cert. This is environmental, not a script defect.
- **My own off-default sets** (scratchpad copy `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\v293r2_gk.py`):
  - GK1: seed 31415, N = 4, M = [[1.4, −0.6], [0.3, 0.9]]·boost(0.9) with det 1.44, θ scale 2.5, 12×12 grid.
  - GK2: seed 99, N = 7, M = swap·boost(0.3) with det −1, θ scale 1.5, f centred at the origin.
  - Result: ALL PASS. C5 at 6.0e-14 and 5.1e-15; C5r below tolerance; C6 asserted (min eigenvalue −0.173 and −0.175; non-multiplicativity 0.29 and 0.75).
- **Teeth controls.** All five fire in all four sets:
  - T1: 5.9 to 10.3;
  - T5: 0.42 to 0.83;
  - T6: the witnesses are absent for the commuting tuple;
  - T7a: relative error 0.16 to 0.68;
  - T7b: 1.4e-2 to 5.2e-2.
- **C6** is now asserted, which closes m1.
- **`make_payload_r2.py`** (from the repo root, as its header says): rc 0. Output is byte-identical to `make_payload_r2.out`, and no file in the proposal folder changed (SHA-1 before and after).
  - Run from inside the proposal folder it fails on `import payload_kit`. The documented invocation is from the root.
- **`payload_kit.py selftest`:** SELFTEST PASS, 23 controls fired.

**6. Independent POSTs** (my own `replace_once` script, not the generator).
- **ch06:**
  - E1: OLD 137 B, `2f34e8cd…`, occurs once. NEW is `e7830b07…` / 1176, equal to src→CRLF.
  - R1b-1 and R1b-2 each occur once.
  - POST `ab03e6b0e16d07b88fc5648bd5d64d63ccaa0611` / 26809, matching the pin and equal to the spliced file.
- **appH:**
  - R6, R7, O1 and O2 each occur once in PRE.
  - The full anchor `\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated` occurs once, preceded by "…close nothing in Problem~A.\r\n\r\n".
  - INS = `916f03f9…` / 6715 B with 56 CRLF, equal to src→CRLF plus one blank CRLF.
  - POST `915c9a1ba6dd4171393c8b89073193aaff40638f` / 1655209, matching the pin and equal to the spliced file.
- **Cert re-run** (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\cert293r2.log`):
  - rc [0, 0, 0, 0];
  - 0 undefined, 0 multiply defined;
  - 0 Overfull hbox (max 0.000pt);
  - 668 pages;
  - the four probes each found once;
  - the diff-check control fired;
  - **CERT PASS**, identical to `cert-r2.log`.
- The working tree is untouched: `git status` is the same as at the start.

**7. Proposal prose and D1-D6.**
- The prose no longer overstates. "Selection-free cut for H_D" is gone; the options table says "not a slice cut, so not a cut for H_D by itself". The 0.85 reading is withdrawn and correctly re-described.
- D1 records the choice and the alternative cut. D2 is "all or none", with O1 and O2 detachable. D3 is dispatch only. D4 uses my amended order (P_ω at first order then O1-a; then slice, momenta and state; then the Missing step). D5 is deferred. D6 is report only. These match r1.

**Literature.** The payload contains no citation. Background items in the prose are not independently verified, and nothing rests on them.

## Findings
- **Resolved:** M1, M2, F1, F2, F3, P2-1, P2-3, P2-4, P4-4, P5-1, P5-3, P5-4 and m1. The optional F5, O1 and O2 are correct and correctly placed.
- **Minor (optional, not required). E2 closer.** "on every background where every k·X is self-adjoint" omits strong continuity. Stone's theorem does not give joint continuity in k ∈ ℝ^m. The paragraph's opening sentence carries the full hypothesis, so the closer is a summary, not a weaker claim. No action is needed; the author may add ", with \(e^{\mathrm ik\cdot X}\) strongly continuous in \(k\)".
- **Minor (optional). O2.** "the cut function" is not ch06 terminology. A possible alternative is "with a dependence on the chosen function \(\omega\)", but O2 is accurate as it stands.
- **Record.** The E2 closer and the item-206 closer both end "…and close nothing in Problem~A." on consecutive paragraphs. This is the established house pattern of items 196-206 and is not a status line. Not flagged.
- No blocking or major findings remain.

## Scope of what is established
- **Exact**, for coordinate matrices with every k·X self-adjoint and strongly continuous in k (the HS class of item 196 (ii), finite matrices, the rank-4 point):
  - ω(J) is bounded, self-adjoint and dagger-commuting on the HS fluctuations, and is built from X alone;
  - it is covariant under Ad_U and under every real affine map;
  - P_ω = 1_R(J) when the J commute, with R bounded and open, and every bounded open R is realisable.
- **First order** (Euclidean section, HS class, square-integrable A and ∂G):
  - (ii) a change of tuple acts as A ↦ A − ∂G;
  - (iii) ω(J^X) − ω(J'_G) = εD_ω[(J−M)_{θ₀(A−∂G)}]. This is nonzero for F≠0, and such X are off shell in the Faddeev–Popov class;
  - the exact plane-wave support formula holds.
- **Definitional (author):** E1.
- **Not established:**
  - P_ω at first order;
  - the ω-dependence of replica data;
  - the slice, momenta, state or algebra on nonconstant backgrounds. E1 is a fluctuation-space cut, not a slice cut, and gives no cut for H_D;
  - ch17's Weyl map or any A-criterion item;
  - non-affine or diffeomorphism covariance;
  - any reflection or pairing;
  - unbounded regions;
  - the domain hypothesis in the first-order equivariant class (L7104-7189);
  - the identification of R with a diamond (still ass:emergent-op and ass:lorentzian).
- **Nothing is DERIVED for a critical-path target.** A, B and G stay OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Emergence is preserved because the definition uses X only. Not a breakthrough.
- **Open avenues, ranked (unchanged from r1):**
  1. O1-a: the L_UV² coefficient of the replica entropy of P_ω is ω-independent. This is the only branch compatible with B's shared proper-time limit (L5298/L5309). It sits in the Moyal-scale regime, which is not treated.
  2. O1-b: a *derived* map from ω to F's regulator (f(ρ), χ, κ). A supplied map would be closure by scope.
  3. The slice, momenta and Gaussian state on P_ω's range, which is upstream of H_D.
  4. An electric-centre or gauge-invariant subalgebra on P_ω.
  - A new relaxation that could widen E1: the domain hypothesis in the first-order equivariant class, and unbounded regions (wedges), which need a separate definition.

## Recommended disposition
Integrate as-is, but only after the author approves D1 and D2 for exactly this text. This is a structural change, M5.

**Author-ready summary.**
- **D1 (adopt E1).** In Presentation A on nonconstant backgrounds, the fluctuation-space projection becomes P_ω, the Weyl functional calculus of the Jordan operators. It applies under the stated domain hypothesis, for bounded open R, with ω a declared choice.
  - It is a choice: a distinct selection-free cut exists (the spectral projection of the Jordan operator of ω Weyl-quantised with X). P_ω is singled out by reproducing 1_R(J) when the J commute.
  - It is not a slice cut and closes nothing.
- **D2 (adopt E2 with R1b, R6, R7).** These are the supporting exact and first-order paragraph and the edits that keep the rest of the manuscript consistent. Integrate D1 and D2 together, all or none.
- **Files and anchors:**
  - `chapters/ch06-entanglement-equilibrium.tex`:
    - E1 replaces L143-145 "On nonconstant / backgrounds … part of Problem~A." (137 B);
    - R1b-1 and R1b-2 follow it.
  - `chapters/appH-microscopic-proofs.tex`:
    - R6 at L2300;
    - O1 at L3408;
    - R7 at L3620;
    - O2 at L8888-8889;
    - E2 inserted before the full anchor `\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated`, directly after item 206's closer.
- **Detachable:** O1 and O2. Each is true without E1, so removing it leaves no text false. **Not detachable:** E1, R1b, E2, R6 and R7.
- **D3-D6** are dispatch or report items only, supported as amended in r1.

## Corrected snippet
None required.

**Integrator instructions** (to be used only after the author approves the exact text):
1. Re-hash the live PREs.
   - If ch06 = `36b2a4de6f2d7bc564d6a0f235b614c683673906` / 25740 and appH = `475b4842d060c3327152dbbce90be1c8f381b57b` / 1648203, write `proposals/293-fund-selection-input/ch06-entanglement-equilibrium-spliced-r2.tex` and `…/appH-microscopic-proofs-spliced-r2.tex` byte for byte over the two chapter files.
   - Equivalently, run `python proposals/293-fund-selection-input/make_payload_r2.py` from the repo root and apply its edits in order: E1, R1b-1, R1b-2 in ch06; then R6, R7, O1, O2, then the E2 splice in appH.
   - Assert POSTs ch06 `ab03e6b0e16d07b88fc5648bd5d64d63ccaa0611` / 26809 and appH `915c9a1ba6dd4171393c8b89073193aaff40638f` / 1655209.
2. If a PRE has moved because of another integration, re-anchor every OLD (each must occur exactly once) and the full E2 anchor (with the item-206 closer and a blank line before it). Recompute the POST, and re-run the cert before writing.
3. If the author detaches O1 and/or O2, omit only those `replace_once` edits. Recompute the appH POST (byte count 1655209 − 124 for O1 and/or − 137 for O2) and re-run the cert; no other change is permitted.
4. Run `python scripts/build_check.py`, which must pass with 0 Overfull boxes over 2pt. Then refresh the digest. Touch no status label.

**Ledger wording** (single writer, ASCII only; use the next item number):
`## <next> - 293-fund-selection-input (STRUCTURAL; author-approved <date>): ch06 sec:ch6-modular - on nonconstant backgrounds the Presentation-A projection restricting the fluctuations is defined by the Weyl functional calculus of the Jordan operators, P_omega = 1_(1/2,inf)(omega(J)), for coordinate matrices with every k.X self-adjoint and strongly continuous in k, on the Hilbert-Schmidt fluctuations, for bounded open R, omega a declared choice (E1, R1b). appH: paragraph "A cut without a selected tuple" before Problem A's Missing step (exact properties; first-order tuple change A -> A - dG and non-removable Moyal residual for F != 0 in the square-integrable class), with consistency edits at L2300, L3620 and echoes at L3408, L8889 [O1/O2 if kept]. Definitional choice plus exact/first-order identities; not a slice cut; closes nothing. ch06 POST ab03e6b0... / 26809; appH POST 915c9a1b... / 1655209; cert 668 pp, 0 Overfull >2pt. No label change: A, B, G remain OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.`
