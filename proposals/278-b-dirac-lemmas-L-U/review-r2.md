VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
The mathematics holds and every snippet from the earlier review is applied verbatim, but one minor wording fix is required before integration. The new paragraph calls a τ-derivative "the first variation" (POST L4250). It then ends by saying it does "not bound the remainder of second order in W of the first variation by O(1)" (POST L4274). The first variation in that closing sentence is the ε-variation dT_n/dε of item 277. Read literally, the two sentences in the same paragraph contradict each other, and this change is what creates the clash (pass-2 P2-3). The fix is a one-sentence replacement; the snippet is below.

## Source reading
- **Full scan:** literal full scan of the manifest at ordinal 192 (5 passes, attestations `scratch/gk278/scan-attestation-{1..5}-of-5.md`). I read all five attestations in full. Coverage:
  - appH L1–2320, L2290–4620, L4590–6900 and L6870–9156: the whole 9156-line file, with overlaps;
  - all 29 non-appH chapter files, each read in full;
  - bib/namcg.bib, checked by hash and entry count (140 entries, no duplicate keys; the item changes no bib entry).
- **Re-hash:** I re-hashed all 31 manifest entries just now (sha1 and byte count). All 31 are OK and none changed.
- **Pins:**
  - live appH is `c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5`, 1,567,674 B, which equals PRE;
  - bib is `2773ecfe179dcf7de3884ed17a9f6cba53962bec`;
  - review-r1.md is `0cb0ae67…`, matching the proposal's pin.
- **Also read in full:** proposal-r2.md, review-r1.md, payload_src_r2.tex (L76–107), and spliced appH L4110–4171 (item 277 after both replacements).
- No file was unreadable.

## Claim under review
- **Claim:** Lemmas L and U of item 277 are written out with explicit constants, uniform in a, τ, s ≤ s₀ and δ/√s. From them:
  - R3 holds with remainder O(nκ²A_G) + O(n√s) + O(1) + E_loc;
  - R4 holds with remainder O(s^{-1/2});
  - T_n has no s⁻¹ ln s term.

  Not claimed: (U3), the O(1) bound on the second-order-in-W remainder of dT_n/dε for data smooth on the base. The researcher took option (B) and records this explicitly as sketched.
- **Original target:** Problem B, δS_D = 0 from the microscopic dynamics, together with the area term. This package is a sub-lemma of the item-277 → item-273 chain.
- **Label, verbatim:** `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` ch17 L123 reads "CRITICAL PATH; OPEN." The two agree, and no label change is proposed.

## Checks performed

**Protocol 5: r1 → r2 diff (direct check)**
- **Snippets.** I took the five fenced snippets from review-r1.md with my own parser. I then applied them, the display `,`→`.` change and the deletion of "with the analogue for two factors \(w_W\)." to payload_src_r1.tex. After whitespace normalisation the result equals payload_src_r2.tex; the only residual is a doubled space produced by my own deletion.
- **Diff contents.** `diff r1 r2` shows nothing beyond the snippets, the inline closer changes ("stated above for the sphere"; the added "They do not bound … by \(O(1)\), and") and the reported line-break moves (space ↔ LF).
- **Edits 1 and 2** are byte-equal to the review fences with CRLF; my independent splice confirms this.

**Reproduction pack (re-run)**
- `make_payload_r2.py`: rc 0. Output is identical to the saved `_out.txt` after CR normalisation; 28 CTRL-FIRED lines; `POST recomputed by slicing: OK d94d0047… 1576693`.
- `independent_post_r2.py`: `INDEPENDENT POST d94d0047… 1576693 == appH-spliced-r2.tex`.
- `payload_kit.py selftest`: SELFTEST PASS (23 controls).
- My own POST script (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk278post.py`):
  - inputs were the live PRE, the review fences and the LF source converted to CRLF plus a trailing blank line;
  - OLD1, OLD2 and the anchor each occur exactly once;
  - payload is 8,829 B, sha1 `665e0c11…`;
  - POST is `d94d0047a7ad9ea40e956a4e220cb3002593679b`, 1,576,693 B, byte-equal to appH-spliced-r2.tex;
  - deltas are +9 and +181 B; "sketched" occurs once.
- Certificate (out of repo): CERT PASS. rc [0,0,0,0]; 0 undefined or multiply defined; Overfull hbox 0; 641 pages; all 4 probes = 1; the diff-check control FIRED.

**Finding 5, checked by hand**
- **Telescoping.** The sum (X_τ−X_0)Y_0Z_0 + X_τ(Y_τ−Y_0)Z_0 + X_τY_τ(Z_τ−Z_0) collapses to X_τY_τZ_τ − X_0Y_0Z_0. The factor product e^{-λ²/4}(−iλe^{-λ²/2})e^{-λ²/4} = F is correct.
- **Duhamel.** e^{itA_τ} − e^{itA_0} = i∫₀ᵗ U_τ(t−σ)(A_τ−A_0)U_0(σ)dσ, with A_τ−A_0 = iτχW. The sign is correct.
- **Factorisation α₁…α₅.** Multiplying the factors back, with R_σ(1−K_σ) = 1 and [U_σ, p(A_σ)] = [U_σ, R_σ] = 0, recovers φ_Q²BX_τU_τφ_{Q'}χWφ_{Q'}U_0Z_0.
  - The symbol of α₂ is (1+iλ)e^{-λ²/4}e^{irλ}, since 1−K = 1+iA.
  - The localisation of α₁ uses [φ̃, R] = −Rc(dφ̃)R, which gives the stated sign.
  - Absorbing the trailing R_τ gives the symbol e^{-λ²/4}e^{irλ}.
  - The Hölder structure is bounded · HS · bounded · bounded · HS, which is trace class.
- **Step 5.** |r| ≤ |t|, and the split at |t| = R/2 gives Gaussian decay in d(Q, Q').
- **Mirror terms.** These check out:
  - in (ΔX)Y_0Z_0, B borrows from Z_0 through its adjoint and χW borrows from Y_0;
  - in X_τY_τ(ΔZ), B borrows from X_τ and χW borrows from Y_τ.
- **§A enumeration.** It matches my r1 classification: only ΔΔY passes. (DL) is stated as unproved and nowhere asserted.
- **§C.** d_Q/2 − 3 ≥ d_Q/4 holds exactly when d_Q ≥ 12. Correct.
- **§D (heat Duhamel).**
  - g(0) = ⟨y, h_τw⟩ and g(1) = ⟨y, h_0w⟩.
  - g′ = θ[⟨A_τ²u, v⟩ − ⟨u, A_0²v⟩] = θ[⟨A_τu, (A_τ−A_0)v⟩ + ⟨(A_τ−A_0)u, A_0v⟩]. This uses u, v ∈ 𝒟 = Dom(A_τ) for every τ.
  - The singularities are (1−r)^{-1/2}(1 + r^{-1/2}) and the mirror term, which are of Beta type and integrable.
  - Correct at the level of detail in the proposal text.

**Adjudication of scan findings that touch this payload**
- **P2-3: must be fixed (Finding 1 below).** At POST L4250, "The first variation at \(\tau=0\) and the remainder of second order are therefore … the \(O(1)\)". Here the variation is the τ-path of T_n, and since τ multiplies W, second order in τ is second order in W. At POST L4274, "They do not bound the remainder of second order in \(W\) of the first variation by \(O(1)\)". Here it is the ε-variation. Both sentences are in the same paragraph, and the second was added in r2. Read literally, they contradict each other.
  - The mathematics is consistent. For T_n the remainder is Tr_rel(χW[F(A_τ)−F(A_0)]): one B plus one insertion, covered by (U2). For dT_n/dε the remainder needs V̂ plus two insertions, which is (U3).
- **P2-2: acceptable; routed as optional.**
  - Item 277's display "Hence, for data smooth on the base, … + O(1)" (POST L4150–4153) keeps its O(1). The scope sentence three lines below now names exactly this bound as sketched.
  - Before this change the whole estimate set was "sketched, not written out", so the O(1) was already at sketch tier. After the change its tier is recorded more precisely. That is consistent and not newly misleading.
  - Sketch tier is defensible here. Power counting gives w_V̂·w_W·w_W·(A_G/s) ~ ε²A_G/s = κ²A_G = O(1). Only the domain step (DL) is missing.
- **O2 (pass 5): confirmed.** After the two replacements, item 277 no longer presents the O(1) bound on the second-order-in-W remainder as written out; NEW2 marks that one bound as sketched. Item 277's other remainders (T_n O(1), doubled-data O(s^{-1/2})) are covered by the written (U1) and (U2), consistent with r1 R3/R4.

**Citations:** none added and bib unchanged, so citecheck was not needed.

## Findings
1. **Severity: minor (required). Location:** payload_src_r2.tex L80–81, which is POST L4250–4251.
   - **Finding:** "The first variation at \(\tau=0\) and the remainder of second order" clashes with the closing sentence's "the remainder of second order in \(W\) of the first variation" (POST L4274).
   - **Reason:** this change introduces a literal contradiction inside the new paragraph.
   - **Required action:** apply the snippet below verbatim (whitespace-only re-breaks allowed). Then re-run the generator and the certificate, add a probe for the new sentence, and re-pin POST.

Earlier findings re-verified:
- r1 F1 (major): resolved by option (B). The snippets are verbatim; the only change in the claim is the scoping that option (B) requires.
- r1 F2, F3, F4: resolved verbatim.
- r1 F5: resolved in the proposal text (§B, §C, §D), as checked above.

## Scope of what is established
- **Derived within the PROGRAMME-CONDITIONAL class of item 277** (`ass:dictionary`, `ass:emergent-op`, `ass:lorentzian`), given the named inputs ALT, Löwner, the diamagnetic inequality for the Friedrichs-AB part, and H_geo:
  - constants C1–C7;
  - Lemma L;
  - (U1) and (U2), uniform as stated;
  - R3 with its explicit remainder;
  - R4 with remainder O(s^{-1/2});
  - no s⁻¹ ln s term;
  - (SI);
  - 1/(1−2|a|) does not appear in Lemma U.
- **Not established:** (U3) and the domain lemma (DL), so R4's O(1) for base-smooth data remains at sketch tier.
- Problem B stays OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. The stationarity step is untouched.
- **Avenues, ranked:**
  1. (DL) for the less-singular extension, uniform in τ, with cell-local bounds. It closes all six second-order types.
  2. Finite-amplitude nonconstant backgrounds for the item-273 class.
  3. c_{−1/2} for L = 1 − 2N̂N̂ᵀ.
  4. H_geo for general Σ.

**Routed list (pre-existing, not caused by item 278; none blocks):**
- **New at ordinal 192:**
  - pass-1 N1: hard-coded "Chapter~5" at appH L2230 and L2301; use `Chapter~\ref{ch:lorentz-decomposition}`.
  - pass-1 N2: appH section titles for A and B differ from the ch17 titles. This is naming only.
  - pass-2 P2-1: appH L4246–4248, the "Friedrichs, not one extension among many" statement for the Dirac sectors, should be restricted to the rays, or should note that the Dirac sectors take the less singular extension at Σ.
  - pass-2 P2-2 (optional): add a local qualifier at the item-277 display for O(1).
  - pass-3 P3-1: in appH L6512, "the commutator … is not itself first-order" is false read literally; use the smallest correction quoted in the attestation.
  - pass-3 P3-2: blank-line cosmetics.
  - pass-4 P4-1: stale ordinal back-references at appH L8352–8362 after item 102. Increment each by one, or name the paragraph.
  - pass-4 P4-2: blank-line cosmetics and three consecutive closers at L8159–8163.
  - pass-5 F5: ch18 L33–54 omits Problems E and N from "What has not been obtained".
- **Carried:**
  - pass-1 F1: the dΓ_F defect at L1514–1519 (author decision);
  - pass-1 F2, F3, F5, F6;
  - pass-3 F1, F2, F3, R-h;
  - pass-4 F1 (G, R7) and F2 (H, R7), both author-only; F3; R-h;
  - pass-5 F1–F4;
  - gk267 F4–F6;
  - C1, C3–C14.

## Recommended disposition
Revise (r3) with the one snippet below only. Then:
- re-run `make_payload_r3`, an independent POST and the certificate, including the probe "For \(T_n\) the derivative in";
- re-pin POST, which changes from d94d0047…;
- keep PRE at c2bc9e9f… / 1,567,674 B and bib at 2773ecfe….

The r3 review can be limited to this diff. The ordinal-192 full scan stays valid as long as all 31 manifest hashes are unchanged.

For the integrator, after an r3 ACCEPT, the plan is:
- single file, appH;
- the two in-line replacements (OLD1→NEW1, OLD2→NEW2), each span exactly once;
- the payload inserted immediately before the single anchor `\paragraph{The interface-deformed cone operator (model classification; not closure).}`, keeping the blank-line join;
- the ledger and frontier wording must keep "at first order about the constant block" and name (U3)/(DL) as the remaining sketched item.

## Corrected snippet
This needs no new physics and no extra assumptions. In payload_src_r2.tex, replace:
```
the reflection \(u\mapsto-u\). The first variation at \(\tau=0\) and the remainder of second order are therefore
\(O(\kappa^2A_G)+O(\sqrt s)\), the \(O(1)\) of the preceding paragraph.
```
with:
```
the reflection \(u\mapsto-u\). For \(T_n\) the derivative in \(\tau\) at \(\tau=0\) and the remainder of second order in
\(\tau\) are therefore \(O(\kappa^2A_G)+O(\sqrt s)\), the \(O(1)\) of the preceding paragraph.
```

Files:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\278-b-dirac-lemmas-L-U\proposal-r2.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\278-b-dirac-lemmas-L-U\payload_src_r2.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\278-b-dirac-lemmas-L-U\appH-spliced-r2.tex`
- my checks: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk278v.py` and `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk278post.py`
