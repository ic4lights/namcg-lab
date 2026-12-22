VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M2 | FLAGS: PROVISIONAL | PROGRESS: first | OPEN: 0/0

## Verdict
The core results check out under independent re-derivation with a different method and off-default parameters. These are the exact quadratic identification of w, the tree-Hessian classification, the one-loop stationarity of X along finite-support displacements, the 1/t decay of the transported part, and the -(a²/4) ln K growth of the first-order response against a convergent exact response. Eight minor wording and scope corrections are required before the payload is accepted as-is. The verdict is PROVISIONAL because I assign M2, which owes a 3(b) full scan.

## Source reading
- **Mode:** digest + targeted reads. This is not a full scan.
- **Digest:** `make_digest --check` printed DIGEST CURRENT. The tree is dirty only because of the accepted 252/253 integrations. Live appH sha1 is `7aaf68cb…`, equal to PRE.
- **Read in full:**
  - appH L2196–2520: the Problem B entry, the missing step, the stationarity/counted-space and fixed-volume paragraphs, the item-252 normalisation paragraph L2372–2447, and the item-253 paragraph L2448–2518.
  - Replica insertion identity L2925–2966.
  - The Schwinger–Dyson paragraph L3225–3237, including 252's in-place correction at L3236.
  - The algebra replica L3259–3277; the Rényi trace and coordinate matrix w L3301–3327; nonconstant Θ L3328–3356; δρ=0 directions L3357–3378.
  - ch03 eq:Smatrix L139–170; ch17 L650–712.
  - Ledger ## 252 and ## 253; review-253-r3 scope and ranking.
- **Delta since the certified 4-pass scan** (`fc20cb3a`, `scratch/gk252/scan-attestation-{1..4}-of-4.md`): `git diff -U0 -- chapters` shows exactly three hunks: L2255–2257, L2372–2518 and L3236. I read all three in full.
- **3(c):** the proposal changes no definition, assumption, scope or status passage. It is a new conditional paragraph only.
- **3(a):** ordinal 169 is not a 5th item.
- **3(b):** since I assign M2, a full scan is owed before the final milestone verdict, hence PROVISIONAL. In my judgement it can be discharged at r2 in either of two ways:
  - a scan of the current tree; or
  - if the orchestrator's protocol admits it, the certified fc20cb3a scan plus a recorded delta attestation for the three hunks above, which I have read.

  I do not claim a full scan.
- Nothing was unreadable.

## Claim under review
- **Claim:** the matrix cover recorded for Tr ρ_D^n of the constant-Θ state is w, which realises (Tr ρ_D^n)^n for the scalar, ghost, a³ and a⁴ components. For w the package claims:
  - (1) A(w) = I_{n²}⊗A(X) + DA[Δ_n] + ½D²A[Δ_n,Δ_n] exactly, with sheet strength r/n.
  - (2) The offset generator u is not a tree zero mode. The only real rotation-covariant tree zero mode is the dilation.
  - (3) The heat traces at the matrix level:
    - the transported part has no area term;
    - the continued first-order partial trace diverges as ln K;
    - the exact response converges.

  So item 252's premise, that the continuation is regular term by term in 1/n−n, fails for w, and item 253's identities do not give its entropy.
- **Target:** Problem B missing step (appH L2225–2234; ch17 L664–665 and L707–710).
- **Ledger label, verbatim** (appH L2203–2205): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Agreement:** ch17 and the appH ledger agree; the critical-path set is A, B, C, D1, E, F, G-derived and N.

## Checks performed
**Reproduction pack (all match):**
- `verify254.py`: 49 PASS, 0 FAIL, 10 controls fired, rc 0. The output is byte-identical to the pinned `verify254_output.txt` apart from the runtime line.
- `payload_kit selftest`: PASS (23 controls).
- Generator: guards CLEAN, all extra controls fired.
  - INS `85cdb1e3…` / 6,860 B / 77 CRLF.
  - POST `ac54feea…` / 1,422,464 B.
  - Anchor PRE L2519 occurs exactly once.
- Quote check: PASS, 4 controls fired.
- Certificate (scratch outside the repo): rc [0,0,0,0]; 0 undefined, 0 multiply defined; Overfull 0 (max 0.000pt); 595 pp; probes 1/1; diff --check control fired; CERT PASS.
- I confirmed that the markdown payload equals `payload_src_r1.tex`, which equals the CRLF payload. Splice `pre[:i]+payload+pre[i:]` equals the spliced file. The payload is ASCII with no bare LF.

**Independent re-derivation** (my own scripts in `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk254\`):
- **E1, the exact identity.** A(Y) = B(Y,Y) is quadratic, so the identity is exact by hand. Numerically, with an explicit column-major superoperator independent of the kron conventions:
  - n=4, θ=0.83, M=5: identity residual 1.8e-15;
  - n² copies exact (0.0);
  - Tr_sh DA = n Σ_r DA(X)[Δ_r] to 7e-15.
  - By hand: block (r,s) gets left Δ_r and right Δ_s, and summing over (r,s) gives the factor n.
- **E2, the tree level, by hand.**
  - uX† = θI and X†u = θ(I−|0⟩⟨0|), so [u,X†] = θ|0⟩⟨0|.
  - [X_c,X_c†] = 2θ(I+(c−1)|0⟩⟨0|), so [X_c,[X_c,X_c†]] = −2θ(c−1)√(2θc)|0⟩⟨1|.
  - H_S u = [X, 2θ|0⟩⟨0|] = −2θ√(2θ)|0⟩⟨1|.
  - For the rotation-covariant class:
    - δ[X,X†]_pp = d_p, and H_S δX = Σ μ_p(d_{p+1}−d_p)|p⟩⟨p+1|;
    - d constant ⇒ Re ε_p ∝ μ_p, which is the dilation;
    - Im ε drops out, so the imaginary directions are diagonal gauge directions.
  - Numerical SVD at θ=0.83, K0=12 and 20: rank K0, null vector ∝ μ_p, and the tip entry of H_S u equals −2θ√(2θ) = −2.13876.
- **2b, the stationarity lemma.** I re-derived the argument:
  - A(Y+α) = A(Y); A(e^{iβ}Y) = A(Y); A(UYU†) is unitarily conjugate to A(Y).
  - So the first-variation density J commutes with every D_α, giving J = λI, and the rotation-phase argument then forces λ = 0.
  - Off-default numerics (K=1200, v = (0.7,−0.3,0.2,0.9), t = 4, 16, 64, 256): response ≈1e-8, which is finite-difference noise.
  - Per-sector responses are individually nonzero (for example −0.389 at l=0, t=1) and cancel only in the sum over l. So C6 is a genuine test of the lemma, not a per-sector triviality.
- **Transported part.** Different method: a finite difference of the adjoint heat trace along X+sΔ_a.
  - a=0.4 and 0.9 decay with ratios 3.91, 3.82, 3.63 per ×4 in t.
  - Edge check at a=0.5 (K=3000, lcut 200 and 400 identical): responses −0.0083, −0.0022, −0.00063 at t = 64, 256, 1024.
  - t·response drifts slowly (−0.53 → −0.64) and is K-sensitive at t=1024. This is consistent with a 1/t law with slowly varying corrections.
  - Any surviving constant is below about 2e-4, compared with 1/8 for −a(1−a)/2 at a=½.
  - Conclusion: this is numerical evidence, not proof (see F6).
- **ln K growth.** Off-default a=0.75 and 0.4, t=10 and 3, K = 500, 1000, 2000, using a finite difference along the linear interpolation of the operator:
  - D1 slopes −0.1451 and −0.0411 against predictions −0.1406 and −0.0400;
  - exact-D increments per ln K are 0.0027 → 0.0016 and 0.0010 → 0.0007, shrinking.
- **Continuum coefficient.** −t∫(4πθ²t)⁻¹θ²a²r⁻² d²x = −(a²/2) ln(R/r₀), with R² = 2θK, gives −(a²/4) ln K. ✓
- **Two-sided block** (offsets 1.25 and 1.75), which the pack does not test: slope −0.0635 against −(c_s−c_r)²/4 = −0.0625. The adjoint block (0.6, 0.6) has a slope near 0. So the ln K coefficient is −(c_s−c_r)²/4 for every block, which is what the continuation needs.
- **Continuation, by hand.** The first-order ln K coefficient per column is (1/n) Σ_{r,s} −((s−r)/n)²/4 = (1/24)(1/n−n) ln K. Its (1−n∂_n) value at n=1 is ln K/12 ≠ 0, so the first-order area term diverges.
- **Attribution.** −k/(2n)(1−k/n) per twist k/n is the summand of the column sum at appH L3316–3317, with the ℓ-sum taken as for the commutative cone. For twists in (−1,0) the mod-1 symmetry x → 1−x gives −|a|(1−|a|)/2.
- **Labels.** `\ref{ass:EE}` resolves; the certificate shows 0 undefined. No `\label` or `\cite` is added, and no bib change. No process language. One scoped status sentence, in house style.
- **Not independently verified:** the literature on the continuum Aharonov–Bohm Born series. It is not cited in the payload and nothing rests on it.

## Findings
- **F1 (minor). Location:** the payload scope sentence.
  - **Finding:** N=∞ (Fock space, K states kept) is not stated, but items 252 and 253 are explicitly finite-N statements.
  - **Reason:** without it, "fails for this cover" could be read as contradicting a finite-N result. It does not: 252 is conditional ("provided …") and 253 disclaims the tip form. So there is no PRIOR-CLAIM-ERROR; the integrated text stays true as conditional text.
  - **Action:** add "\(N=\infty\) with \(K\) Fock states kept" to the scope sentence.
- **F2 (minor). Location:** "Every function \(\operatorname{Tr}f(A(Y))\) of the spectrum …".
  - **Finding:** at N=∞, Tr f(A(X)) is infinite, and f'(A)DA[v] need not be trace class (for example ln det at m=0). The argument and checks cover the first variation of the heat trace.
  - **Action:** restrict to the heat trace and define its first variation (snippet S4).
- **F3 (minor). Location:** "Its constant is … \(-a(1-a)/2\) …, whose part \(-|a|/2\) …".
  - **Finding:** this is internally inconsistent: −a(1−a)/2 contains −a/2, not −|a|/2. The ℓ-sum convention is also missing; with a sharp ℓ cutoff the constant would be −a/2.
  - **Action:** use snippet S6.
- **F4 (minor). Location:** paragraph 1.
  - **Finding:** w realises (Tr ρ_D^n)^n, not Tr ρ_D^n. Also, "the n² copies of the normalisation" misnames 252's n-copy normalisation.
  - **Action:** use snippets S1 and S2.
- **F5 (minor). Location:** "The tip of this cover is therefore carried by …".
  - **Finding:** A(w)−I⊗A(X) is not supported at the tip, since Δ_r decays only like p^{-1/2}. Calling it "the tip" invites confusion with 252's branch-supported P.
  - **Action:** use snippet S3.
- **F6 (minor). Location:** "the transported part of the tip contributes no constant …" and "The exact difference converges".
  - **Finding:** both are numerical conclusions stated flatly. My large-t run shows slow drift.
  - **Action:** add "within these checks" (snippet S5).
- **F7 (minor). Location:** "beyond first order in the displacement".
  - **Finding:** the constant's −|a|/2 part is non-analytic. "Beyond first order" suggests an O(a²) effect.
  - **Action:** use snippet S7.
- **F8 (minor, record only). Location:** proposal L311.
  - **Finding:** the continuation coefficient is garbled ("−2·(1/4)·B_2·ln K/… ∝ (1/6) ln K").
  - **Action:** in r2, state it cleanly: per column (1/24)(1/n−n) ln K, that is +ln K/12 per component under (1−n∂_n), against the finite 1/6. The researcher should confirm this from the script.
- **After revision:** re-run the generator, quote check and certificate, and re-pin INS/POST.

## Scope of what is established
**Proved exactly** (N=∞, constant Θ, w, Gaussian order):
- the identification E1 and the partial-trace formula;
- the tree-level classification (Yang–Mills term, rotation-covariant displacements about X): u is not a zero mode, its image is tip-localised, the only real zero mode is the dilation, and the imaginary directions are gauge;
- one-loop heat-trace stationarity of X along finite-support adjoint displacements.

**Numerical with a continuum explanation** (heat traces at large t, commutative-cone continuation):
- the transported part has no area term;
- the first-order response diverges as ln K, with coefficient −(Δc)²/4 per block;
- the exact response converges.

**Conditional consequence:** within these hypotheses, item 252's regularity premise fails for w, and item 253's tip mechanism does not give w's entropy.

**Classification:** a bounded no-go plus identification. DERIVED nothing on the critical path; PROGRAMME-CONDITIONAL. Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; no label change; not a breakthrough. M2 is warranted because the package rules out, within its class, the route that review-253-r3 ranked first (tip form of the actual cover). It genuinely redirects the target.

**Exact no-go class:** H1–H7 as listed in the proposal, plus N=∞ and the heat-trace-constant level.

**Ranked open relaxations:**
1. **Relative-twist (bifundamental) response of the actual cover** (avenue 1; ungated, matrix-side, top). Derive δS_D of w from the exact (all-order) single-twist block responses under the pull-back transport rule, then test it on δρ=0 directions. It must not rely on first-order expansion in Δ, which this package shows fails.
2. **Nonconstant Θ (drop H1)** via the radial transport rule ww† = Φ(J). This combines naturally with 1.
3. **Θ adjusting with n (Lewkowycz–Maldacena/Dong type).** It consumes the exact tip-localised tree violation [X_c,[X_c,X_c†]] ∝ (c−1)|0⟩⟨1|. Medium-low feasibility.
4. **Finite-N analogue (drop N=∞).** The divergence is infrared (ln K). At finite N, the gap between the first-order formula and the exact response becomes a finite ~(ln N)/12 per component. This quantifies, rather than removes, the failure of the premise.
5. **Edge-mode reading of the bifundamental blocks** (scout S5). Constraint-type.
6. **Record only:** non-rotation-covariant displacements, the cubic term, and boundary terms for the dilation lead.

## Recommended disposition
Revise (minor), then integrate. Before the final M2 verdict, discharge the 3(b) scan as described under Source reading.

## Corrected snippet
These need no new physics. The only addition, N=∞, is already the setting of the paragraph.

- **S1:** replace "The cover of … components;" with: "At \(N=\infty\) the matrix realisation of a replica of \(\operatorname{Tr}\rho_D^n\) recorded in this appendix is the coordinate matrix \(w\) of the paragraph on the R\'enyi trace of the constant-\(\Theta\) state, which realises \((\operatorname{Tr}\rho_D^n)^n\) for the scalar, ghost, \(a^3\) and \(a^4\) components;"
- **S2:** "gives the \(n^2\) copies of the normalisation" → "gives the \(n^2\) copies of the \(n=1\) operator subtracted in that paragraph".
- **S3:** "The tip of this cover is therefore carried by a displacement" → "The difference \(A(w)-\mathbb I_{n^2}\otimes A(X)\), which takes the place of the contact term of the paragraph on the normalisation and is not supported at the tip, is therefore carried by a displacement".
- **S4:** "Every function \(\operatorname{Tr}f(A(Y))\) of the spectrum is unchanged under" → "The heat trace \(\operatorname{Tr}e^{-tA(Y)}\) is unchanged under". Then replace "so the first variation of such a function at \(X\) vanishes" with "so its first variation \(-t\operatorname{Tr}\bigl(e^{-tA(X)}DA(X)[v]\bigr)\), which is finite for \(v\) of finite support, vanishes".
- **S5:** "the transported part of the tip contributes no constant" → "within these checks the transported part contributes no constant". Also "The exact difference converges as \(K\) grows" → "Within these checks the exact difference converges as \(K\) grows".
- **S6:** "Its constant is the regular-branch value \(-a(1-a)/2\) recorded in the paragraph on the R\'enyi trace, whose part \(-|a|/2\) is not analytic at \(a=0\)," → "With the sum over \(\ell\) as for the commutative cone its constant is the regular-branch value \(-\lvert a\rvert(1-\lvert a\rvert)/2\), the summand at \(a=k/n\) of the column sum of the paragraph on the R\'enyi trace, which is not analytic at \(a=0\),".
- **S7:** "The area term is carried by the twist between sheets, beyond first order in the displacement of the background." → "The area term is carried by the twist between sheets and is not produced at first order in the displacement of the background."
- **S8 (scope):** "These statements are for the constant-\(\Theta\) state," → "These statements are for \(N=\infty\) with \(K\) Fock states kept, the constant-\(\Theta\) state,". Then replace "…, the ghost weighting, the fixed-volume class or Assumption~\ref{ass:EE}." with "…, the ghost weighting or the fixed-volume class, and they do not derive Assumption~\ref{ass:EE}."

**Key paths:**
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\254-b-tip-form-algebra-replica\proposal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\254-b-tip-form-algebra-replica\payload_r1_crlf.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex`
- Gatekeeper checks: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk254\gk_c.py`, `gk_tr3.py`, `gk_ab.py`, `gk_two.py`, `gk_c6.py` and `v.txt`, all in that folder.
