VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/2

## Verdict
The core mathematics holds. I re-derived it, and every reproduction and certificate step matches the pack. Two passages of the payload overstate its scope, and they must be reworded before acceptance:
- **KSG and the regulator.** The KSG region is itself a Jordan-type (midpoint) cut, so the "escape" from extensive entropy rests on the proper-time-limit hypothesis, not on the choice of cut.
- **ch06 wording.** The claim that the Jordan cut "realises" the ch06 spectral-projection prescription contradicts the payload's own part (i).

## Source reading
- **Mode:** digest + targeted reads. This is not a full scan.
- **Digest:** `make_digest.py --check` printed DIGEST CURRENT. The digest shows head 9bc24c2 and `dirty-chapters: yes`.
- **Working tree:**
  - appH sha1 b06c801a… / 1,451,393 B, equal to PRE;
  - bib sha1 79a2d7dc… / 42,924 B.
  - Both are unchanged after all my runs, and `git status` is unchanged.
- **Read in full:**
  - CLAUDE.md and MILESTONE.md.
  - appH L2196-2240: Problem B ledger label and Missing step.
  - appH L2800-2915: the item-257 paragraph and the anchor.
  - appH L3296-3316: the F-gate.
  - appH L3650-3720: item 139 and its neighbours.
  - appH L3761-3790: P, and the Dirichlet-to-Neumann (DtN) paragraph.
  - appH L4024-4043: H_loc.
  - appH L146-218: the rank-4 Weyl pairs.
  - appH L6928-6972 and L7040-7050: G exit (i), and the FFHS paragraphs.
  - ch06 L60-140: `ass:EE` and `sec:ch6-modular`, including L125-130.
  - ch03: `ass:dictionary` and `eq:LUV-def`.
  - ch17 L650-712.
  - ledger blocks "## 257" and "item 139".
  - proposals/139-b-trrho-replica/review-r2.md.
  - sme-scout-20261221-2249 T2, T6-T9 and §3-4.
- **Chapter grep** for "spectral projection", "Jordan" and "relational": only ch06:128, appH:6944 and the item-139/257 lines are relevant.
- **3(c) decision:** not triggered, provided F2 is fixed.
  - 𝒜^J_D is a conditional construction added in appH. It edits no definition, assumption, scope or status passage, and ch06 is untouched.
  - The unrevised sentence "realises … the cut … in Section `sec:ch6-modular`" asserts a reading of a definition. That is the reason F2 is required.
- **3(b):** not applicable (no M-code). **3(a):** not due (next at ordinal 177).
- **Unreadable files:** none.

## Claim under review
- **Claims:**
  1. Exact superoperator identities for J_μ = ½(L+R) and ad_μ = L−R.
  2. At constant Θ, the Weyl map carries the joint spectral projections 1_R(J) to region indicators, giving a dictionary-free cut.
  3. 𝒜^J_D, for bounded D in the slice x²=0, carries the reduced state of the item-257 ρ_D. Hence, under H_loc and H_Λ, its L_UV² term is A_G(∂D)Σw tr𝕀Λ²/48π.
  4. Bounded comparisons with target-space (FFHS) blocks:
     - time-paired coordinate: no slice fields;
     - planar space-space cut: unitarily equivalent to the Jordan cut;
     - MI monotone;
     - disc block extensive without a field regulator.
  5. A defect ¼ad_C for nonconstant Θ.
- **Target:** Problem B. Ledger, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
  - ch17 item 5 and the completion clause: `ass:EE` is a lemma, with fixed-volume tensor-block stationarity and no `ass:dictionary`.
  - No discrepancy between ch17 and appH. The current critical path is A, B, C, D1, E, F, G-derived, N.
- **Not a repeat of item 139.** Item 139 used the wedge "of fields smeared in the Weyl symbol". This package carries out avenue 2 of review-139-r2 ("a relational or spectral-projector wedge, which removes the choice of the Weyl-symbol subsystem"). For half-spaces 𝒜^J equals the item-139 wedge algebra. What is new: the intrinsic J-definition, bounded D, the c=0 selection, and the analysis of target-space blocks.

## Checks performed
**Independent re-derivation, by hand, in a different way from the scripts.**
- **Superoperator identities.** L_A and R_B commute; [L_a,L_b] = L_C; R_aR_b = R_{ba}, so [R_a,R_b] = −R_C. This gives:
  - [J,J] = ¼(L_C−R_C) = ¼ad_C ✓
  - [J_a,ad_b] = ½(L_C+R_C) ✓
  - [ad,ad] = ad_C ✓
  - J commutes with † ✓
  - Central C: [x^μ, iΘ^{νρ}∂_ρ]f = iΘ^{μν}f ✓
- **Moyal products.** x⋆f terminates at first order, so the Jordan product of x with f is xf and ad_μ ↔ iΘ^{μν}∂_ν ✓.
  - Radial g = (x³)²+(x⁴)²: the even second-order term gives (1/2!)(i/2)²·2θ₂²Δf = −¼θ₂²Δf ✓.
  - Poisson limit: ad_{iΘ^{ab}} f ≈ −Θ^{cd}∂_cΘ^{ab}∂_d f, first order ✓.
- **Midpoint-kernel lemma.** Weyl kernel K(q′,q″) = (2πθ₁)⁻¹∫F(mid,p)e^{ip(q′−q″)/θ₁}dp.
  - f δ(x²) gives f(mid)/(2πθ₁), and f δ′ gives ∝ f(mid)(q′−q″) ✓.
  - In-in block: for any I with Ī of positive measure, every u has a positive-measure set of y with an endpoint outside I, so f ≡ 0 ✓.
  - Off-diagonal-inclusive part: the midpoints of Ī×Ī are ℝ for bounded I and (−∞,0] for I = (0,∞), giving the Jordan wedge ✓.
- **c = 0 uniqueness.** On e^{ik₂x²}, J₁ + c·ad₁ = x¹ − cθ₁k₂. The half-line image is k₂-flat for f ≠ 0 only if c = 0. This is within the stated one-parameter family only ✓.
- **Planar cut.** L,R_{X³} = x³ ∓ ½θ₂k₄. The in-in block is x³ > ½θ₂|k₄| and the off-diagonal-inclusive part is x³ > −½θ₂|k₄| ✓.
  - The multiplier e^{∓i(θ₂/2)|k₄|k₃} is conjugated under k → −k, so it is real. It acts identically on φ and π, so it is symplectic. It is a function of momenta, so it fixes the vacuum ✓.
- **MI.** Each transverse mode is a 1+1 field after rescaling x² away. Its mass is m = (r²k₁² + k₄²)^{1/2}, with r = θ₁/θ₂, and the separation is δ(1 + θ₂|u₄|/δ²).
  - After u₁ → r·u₁, the Jacobian cancels in the ratio, so h depends on t = θ₂/δ² alone ✓.
  - h is non-increasing by monotonicity, and h(0) = 1 ✓.
  - The two block subsystems commute (disjoint per-mode supports) ✓.
- **Identification with item 257.** At the constant block every bosonic operator is Box. The coefficient fields are P-invariant (L4026, L3695), so the doubled data equal the data, and the Gaussian action is exactly local in the Weyl symbol at Gaussian order, without the Poisson limit.
  - The equality of the reduced state with the 257 ρ_D therefore needs no window. The L_UV² coefficient is the s^{-1} coefficient of the relative heat trace on the cover, which is ℓ-independent.
  - The regulator is H_Λ, an externally imposed proper-time limit. If Λ ~ L_UV ~ Θ^{-1/2}, this term dominates only for Λℓ ≫ 1 (see F1).
  - The identification does not use `ass:EE` equality, and the payload says so.
  - For scalars, 𝒜^J_D is a CCR factor. The commutant is not claimed in the payload, and gauge invariance and the centre are listed as untreated.
- **Time-direction claim:** verified, within blocks of 1_I(X¹) for intervals I.
- **Nonconstant-Θ pointer:** the "constant-Θ canonical pair" correctly points to the rank-4 Weyl pairs (appH L164-170).

**Reproduction pack.**
- `payload_kit selftest`: SELFTEST PASS (23 controls).
- `verify_258.py` default output is byte-identical to `verify_258.out` (23 PASS, 0 failures). Off-default `--seed 13 --dim 7 --theta 0.7`: 23 PASS, 0 failures, `A-CTRL` = 1.768.
- `disc_block_258.py` default output is byte-identical to `disc_block_258.out` (22 s). My own off-default runs:
  - μ = 0.2, ktr 1500, M = 24..192: S/M 0.429 → 0.455, last slope 1.019.
  - μ = 0.02, ktr 2400, M = 50..400: S/M 0.465 → 0.468, last slope 1.0015.
  - Linear growth in M is confirmed.
- `gen_payload_258.py` output is byte-identical to `gen_output_r1.txt`: 34 CTRL-FIRED (23 kit + 6 BCTRL + 5 XCTRL), 0 DEAD. INS 20529a2e… 8,813 B, 98 CRLF.
- **POST recomputed by my own slicing.** The source converted to CRLF, plus one CRLF for the blank line before the anchor, gives appH **5e0fa39c… / 1,460,206 B** and bib **512f1c1d… / 43,314 B** (old + CRLF + entry). No lone CR/LF, no BOM. The anchor occurs exactly once, at PRE L2912.
- `check_quoted_258.py`: ALL OK, CTRL FIRED, CTRL2 FIRED.
- **Certificate** (scratch outside the repo, both spliced files): rc = [0,0,0,0]; 0 undefined, 0 multiply defined, 0 bibtex warnings; Overfull 0 (max 0.000pt); 607 pages; probe 2; diff-check control FIRED; **CERT PASS**.

**Citations.**
- `citecheck`, run on a scratch copy:
  - KarczmarekSabellaGarnier2014: **VERIFIED** (doi ok; arxiv ok). The key is unique, and the entry style matches existing entries.
  - FFHS: doi ok, arXiv NETWORK-ERROR. This is an existing key.
- I read the KSG body (pdftotext of arXiv 1310.8345), §2.3 and §3. The cap is "the set of matrix elements {⟨m₁|·|m₂⟩ | m₁+m₂ > 2j cos α}", regulated only by N, with S = N·F(α).
- FFHS (arXiv HTML §2): the subsystem is "X_ΣΣ ≡ ΘXΘ", with ℋ_ΣΣ̄ in ℋ_out (eq. 2.15). This supports "the block QφQ, the subsystem of [FFHS]".

**Payload hygiene.**
- No label change, no closure claim.
- One closing status sentence, following the appH convention.
- No process language; all refs and cites resolve; CRLF.

## Findings
**F1. Major. The KSG comparison and the "no condition relating the size of D to Θ" clause.**
- **Location:** payload (iii), its last two sentences, and the last sentence of the *Slice* part.
- **Finding:** KSG's polar cap is the set of |m₁⟩⟨m₂| with m₁+m₂ above a threshold. That is exactly a half-line spectral projection of the Jordan action of L_z (J_z|m₁⟩⟨m₂| = ½(m₁+m₂)|m₁⟩⟨m₂|). So KSG's extensive entropy is that of a Jordan-type cut under the matrix-basis regulator. The payload's contrast ("regulated on the cover by the proper-time limit … the extensive growth does not arise there") implies the Jordan cut escapes KSG by its *kind*, when it escapes only by the regulator hypothesis H_Λ.
- **Why it matters:** this is the central risk to the cut sector, and it is the one ranked avenue (b) would test. Separately, "no condition relating the size of D to Θ" is true of the identification and of the s^{-1} coefficient, but not of the dominance of that term: that needs Λ_UV·ℓ ≫ 1, and for Λ ~ L_UV that is ℓ ≫ Θ^{1/2}.
- **Required action:** replace as in the corrected snippet (a)-(b). Then re-run the quote-check, the generator and the certificate.

**F2. Major. The claim that the Jordan cut "realises" the ch06 prescription.**
- **Location:** payload, first part: "and it realises at this background the cut by spectral projections of the coordinate matrices in Section~\ref{sec:ch6-modular}."
- **Finding:** ch06 L127-129 speaks of "the spectral projections of \(\hat X^\mu\)". Read literally, a projection 1_I(X¹) on the space on which the matrices act gives the blocks that the payload's own (i) shows contain no slice field. The Jordan projections are of different operators (the J_μ acting on HS). The sentence asserts a reading of a definition (risking 3(c)/M5) and is inconsistent with (i).
- **Required action:** use snippet (c). Leave ch06 unedited, as the proposal intends.

**F3. Minor. Notation.**
- **Location:** "1_{D×ℝ}(J_1,J_3,J_4)".
- **Finding:** the index set is three-dimensional but the indicator is four-dimensional.
- **Required action:** write \(1_D(J_1,J_3,J_4)\).

**F4. Minor. "the entropy of 𝒜^J_D, summed over the components".**
- **Finding:** for the ghosts and the gauge-fixed connection components this is a replica quantity, not a von Neumann entropy. Item 257 calls it the replica entropy.
- **Required action:** see snippet (d).

**F5. Minor (pack, no action on the payload).** The E1 check (a ring shifted by whole sites) only tests translation invariance of a ring. The planar equivalence rests on the analytic argument, which I verified. The `E-CTRL` value at θ = 0.7 equals the default because of site rounding.

**Observation, not a finding.** At the constant block, appH L6944 (Problem G exit (i): "not a cover path integral … requires a dictionary-type identification … not derived") is now partly superseded by the Jordan cut. This is not a prior-claim error, because that passage is a generic Presentation-A statement. It should be followed up in a separate Problem G package.

## Scope of what is established
**Established (exact):**
- the superoperator identities, for all matrices;
- at central C, the commuting J and the Weyl intertwining 1_R(J) ↔ 1_R;
- the midpoint-kernel lemma and the c = 0 selection within J₁ + c·ad₁;
- the X¹-interval blocks contain no slice field (time-paired direction, intervals I ≠ ℝ);
- planar space-space blocks are unitarily equivalent to the Jordan half-space, for translation-commuting regularisations;
- MI: block ≤ Jordan, with h(θ₂/δ²) non-increasing and h(0) = 1;
- the defect ¼ad_C, which is first order (Θ∂Θ) in the Poisson limit.

**Numerical:** the disc in-in block entropy grows linearly in M with only the matrix basis as cutoff (confirmed at my off-default parameters).

**PROGRAMME-CONDITIONAL:**
- the L_UV² term of 𝒜^J_D's replica entropy, on H_loc and H_Λ of item 257;
- the diamond reading, on `ass:emergent-op` and `ass:lorentzian`;
- the coefficient, which is F-gated.

**Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.** Neither `ass:EE` nor stationarity is derived. No label change. Not M1: inherited hypotheses, constant block only. Not M2: the block obstruction is narrow and concerns a route that is not open in the manuscript. Not a breakthrough.

**Bounded no-go class:** projections 1_I(X¹), I an interval, of the coordinate paired with Euclidean time; constant block; Gaussian order; product structure.

**Open relaxations, ranked:**
1. **A regulator supplied by the matrix algebra for the Jordan cut.** Relaxes H_Λ. Test the Jordan cut (not the in-in block) with matrix-basis or cell-count truncation on the Moyal plane. KSG indicates extensivity is the risk. This is decisive for P_A in the cut sector.
2. **The Jordan cut on the rank-4 Weyl pair.** Relaxes constant Θ. The pair (ζ,p) is canonical, so its Jordan operators commute exactly. Transfers to A, but needs selection of the pair.
3. **H_loc at the constant block.** The flat branched cover over a smooth closed ∂D; possibly reducible to published cone heat-kernel results (SME-checkable).
4. **Gauge invariance and centre of 𝒜^J_D** (Gauss law via ad_μ; T9).
5. **Moyal corrections and interactions beyond Gaussian order**, where the Jordan cut stops being local.
6. **Non-product or coherent-state (Berezin) projections on H.** Relaxes the interval-block class of the negative; low priority.

## Recommended disposition
Revise, then integrate. For r2:
- apply snippets (a)-(d);
- regenerate the payload and splice;
- re-run the quote-check (the decimal set is unchanged), the generator controls and the certificate;
- report the new INS and POST hashes.

The bib entry and bib POST (512f1c1d… / 43,314 B) are acceptable as they stand. The integrator must use the r2 hashes, not r1's.

## Corrected snippet
No new physics or assumptions. All four changes are edits to `payload_src_r1.tex`.

**(a)** Replace the last two sentences of part (iii) ("Such an entropy is extensive, … does not arise there.") with:
```latex
Such an entropy is extensive, as found on the fuzzy sphere for the polar cap defined through the symbol map, where it
grows linearly in the matrix size~\cite{KarczmarekSabellaGarnier2014}. That cap is the set of matrix elements
\(\lvert m_1\rangle\langle m_2\rvert\) with \(m_1+m_2\) above a threshold, a cut by the Jordan action of a coordinate
matrix, so the extensive growth there is a property of the regulator given by the matrix basis. The form of the
\(\LUV^2\) term of \(\mathcal A^J_D\) above rests on the proper-time limits of the preceding paragraph; whether it
persists when the regulator is supplied by the matrix algebra is not shown.
```

**(b)** Replace "for every smooth bounded \(D\), with no condition relating the size of \(D\) to \(\Theta\)." with:
```latex
for every smooth bounded \(D\). The identification needs no condition relating the size of \(D\) to \(\Theta\); that
this term dominates requires the size of \(D\) to be large compared with the inverse proper-time limits.
```

**(c)** Replace "…without Assumption~\ref{ass:dictionary}, and it realises at this background the cut by spectral projections of the coordinate matrices in Section~\ref{sec:ch6-modular}." with:
```latex
without Assumption~\ref{ass:dictionary}. Its projections are those of the commuting \(J_\mu\), not of the
\(X^\mu\) named in Section~\ref{sec:ch6-modular}; a spectral projection of one \(X^\mu\) on the space on which the
matrices act gives the blocks treated below.
```

**(d)** Replace "the entropy of \(\mathcal A^J_D\), summed over the components with the weights \(w_s\) of that paragraph," with "the replica entropy of \(\mathcal A^J_D\), summed over the components with the weights \(w_s\) of that paragraph,". Also change \(1_{D\times\mathbb R}(J_1,J_3,J_4)\) to \(1_D(J_1,J_3,J_4)\).

**Paths:**
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\258-b-relational-wedge\proposal-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\258-b-relational-wedge\payload_src_r1.tex
- KSG text extract I read: C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\ksg\k.txt
