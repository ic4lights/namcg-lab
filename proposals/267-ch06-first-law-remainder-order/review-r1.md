VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 0/1

## Verdict
The order correction is right. Both leading terms are O(ℓ⁴), and for first variations about Minkowski with conformal matter the remainder is O(ℓ⁶). The repaired lem:point proof is valid. The reproduction pack, the generator, the kit selftest and the certificate all reproduce byte-identically. One major tier fix (F1) and one minor wording fix (F2) are still needed in the payload text. A separate, pre-existing PRIOR-CLAIM-ERROR in ch07 eq:deltaA-G (F3) is verified and routed as its own item.

## Source reading
- **Full scan.** Literal full scan of the current manifest completed in 5 passes (attestations listed):
  - `scratch/gk267/scan-attestation-1-of-5.md`: appH L1–2220
  - `scratch/gk267/scan-attestation-2-of-5.md`: appH L2190–4420
  - `scratch/gk267/scan-attestation-3-of-5.md`: appH L4390–6620
  - `scratch/gk267/scan-attestation-4-of-5.md`: appH L6590–8702
  - `scratch/gk267/scan-attestation-5-of-5.md`: the other 29 chapter files

  All five claim complete reads. This discharges the 3(a) rotation at ordinal 182 and 3(c) for this package. It is the first literal full scan since ordinal 158.
- **Manifest still current.** I re-hashed all 30 `chapters/*.tex` files against `scratch/gk267/manifest-sha1.txt`: 30 entries, 0 mismatches, none missing. `bib/namcg.bib` is also unchanged (f41cd0c0…).
- **Working tree.** HEAD is e0843d8 plus the uncommitted accepted item 266 in appH (85ed18dc…, 1,524,996 B). This is expected under the 2026-10-15 directive.
- **My own targeted reads:**
  - ch06 L40–420
  - ch07 L1–459
  - appB L115–164
  - appH L2199–2206 (Problem B label)
  - ch17 L30–37 and L119–136
  - the Jacobson 1505.04753 v4 body (pdftotext): eqs. (3), (7), (21), the text after (21), and the discussion

## Claim under review
- **The error.** ch06 eq:HD-boost, eq:first-law and eq:first-law-zero, the text at ch06 L173, prop:ward ("to first order in ℓ"), ch07 eq:deltaA-G and eq:mass-identity, and appB L142 all state additive O(ℓ³) remainders. Both leading terms are O(ℓ⁴), so those remainders are larger than the terms they qualify.
- **The correction.**
  - O(ℓ⁶) remainders, scoped to first variations about Minkowski with smooth fields and the conformal-matter form.
  - A new eq:ball-moment.
  - A repaired lem:point proof: choose an axis, divide by ℓ⁴, and use a two-axis difference plus tracelessness for an axis-independent term.
- **Target.** This is an M3 correction of merged text, not a ledger problem.
- **Problem B.** appH L2203–2205, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17 L123–124: "*CRITICAL PATH; OPEN.* The fixed-algebra first-law identity is established, but not the required stationarity." ch17 L131–133 adds: "A result that holds only for conformal fluctuations must be flagged as such, because the tensor block is not conformal." There is no discrepancy between the ledger and ch17. thm:mT stays a conditional result (ch17 L34–35).

## Checks performed
**Reproduction pack (all match):**
- `orders_check.py`: rc 0, output byte-identical to `orders_check.out`, 22 PASS lines plus "ALL PASS".
- `make_payload_r1.py`: rc 0, output byte-identical to `make_payload_r1.out`.
  - 241 CTRL-FIRED, 0 CTRL-DEAD.
  - "payload guards: CLEAN" ×11 and "escape-survival: OK" ×11. These include the HTML-entity and backslash-survival guards, each with a control.
  - Rewritten spliced files are byte-identical to the pinned ones (sha1 -c OK).
- `payload_kit.py selftest`: SELFTEST PASS, 23 positive controls fired.

**Independent POST recomputation.** My own parser reads `edits_r1.txt`, converts LF to CRLF, and applies each edit with an exact count==1 check:

| File | PRE sha1 / size | POST sha1 / size | Per-edit deltas |
|---|---|---|---|
| ch06 | b16db838… / 20384 | 063d762f8f9bab724e96ee8ad867506a3e8fc7ba / 22561 | +0, +38, +0, +2105, +0, +34 |
| ch07 | 70e4b582… / 20136 | 55eb989d6d0ad59006190f87c7e8c711aa785bef / 20684 | +0, +19, +0, +529 |
| appB | fcf75e5a… / 8789 | 0ad481d1d81b5f1c42b09a370c33728f50986423 / 8887 | +98 |

- Every OLD string occurs exactly once.
- POST equals the spliced files byte for byte.
- No bare LF, and no remaining O(\ell^3).

**Certificate.** Out-of-repo, all three spliced files:
- rc [0,0,0,0]
- undefined citations 0, undefined references 0, multiply defined 0
- Overfull hbox: total 0, >2pt 0
- 625 pages; probes 1/1/1
- diff --check control FIRED
- CERT PASS, identical to `cert_r1.out`

**Independent re-derivation** (`gk_check.py` in the scratchpad: different method, off-default inputs, seed 20261222). It uses exact sphere-monomial Γ-integrals and random integer polynomial data, not the researcher's symbolic general coefficients.
- **(A) Ball moment.** Generic degree-7 X. Only powers ℓ⁴, ℓ⁶, ℓ⁸, ℓ¹⁰ appear. ℓ⁴ coefficient = (4πκ/15)X(p); ℓ⁶ coefficient = (4πκ/15)(1/14)ΔX(p); odd powers are exactly 0.
  - By hand: (κ/2ℓ)·4π(ℓ⁵/3 − ℓ⁵/5) = 4πκℓ⁴/15.
  - With dΣ^μ = u^μdV, the first law becomes (8π²/15)ℓ⁴[δT_uu − δG_uu/(8πG)], which is the correct Jacobson sign.
- **(B) Fixed-volume area.** Coordinate sphere, generic degree-6 h_ij, δA|_V = δA − (2/ℓ)δV.
  - Only powers ℓ⁴, ℓ⁶, ℓ⁸ appear. ℓ⁴ coefficient = −(2π/15)R⁽¹⁾_Σ(p); ℓ⁶ coefficient = −(π/105)ΔR⁽¹⁾_Σ(p). The ℓ², ℓ³, ℓ⁵ and ℓ⁷ coefficients are 0.
  - A pure-gauge h (degree-5 vector) gives exactly 0, which settles the coordinate-sphere versus geodesic-sphere question at first order.
- **(C) Linearised Einstein tensor.**
  - G⁽¹⁾₀₀ − R⁽¹⁾_Σ/2 = 0 for a general h_{μν}(t,x). So δA|_V = −(4π/15)ℓ⁴δG_uu + O(ℓ⁶).
  - G⁽¹⁾_{μν}[T] = −½E_{μν}[T] for traceless T, with E as in eq:einstein-op. This is used for F3.
- **(D) lem:point.**
  - T_uu constant on the unit hyperboloid (14 sampled axes) gives T = diag(c,−c,−c,−c) = −cη. Tracelessness (η-trace −4c) forces c = 0.
  - Polarisation: a quadratic form that vanishes on the open timelike cone is zero.
  - The repaired argument is correct: integral = −(4πκ/15)ℓ⁴m²T_uu(x₀) + O(ℓ⁶) by eq:ball-moment, and integral = O(ℓ⁶) by eq:mass-identity, so the ℓ⁴ coefficient vanishes. The two-axis subtraction is exact at fixed centre and ℓ.
  - I read the robustness sentence as conditional ("If…"), but see F1.

**Literature.** I read the Jacobson 1505.04753 v4 body myself (pdftotext of the fetched PDF).
- Eq. (7): δA|_V = −Ω_{d−2}ℓ^d/(d²−1) G₀₀, which is −(4π/15)ℓ⁴G₀₀ at d = 4.
- Eq. (21): an additional term δX that is "a spacetime scalar", followed by "in general X may carry ℓ dependence and can dominate at small ℓ" and "(21) refers only to the expectation value, and only to lowest order in the radius of the ball".
- Discussion: "neglected terms of order ℓ/L_curv".
- Eq. (3): the volume deficit −Ω ℓ^{d+1}R/(6(d−1)(d+1)), with R the spatial Ricci scalar.
- The E4 attributions match the body.
- `citecheck Jacobson2016`: NO-IDENTIFIER. The entry has no DOI or eprint, so the record metadata is not independently verified by the tool. The body was verified by hand as above.

**Mechanics.**
- New label eq:ball-moment is defined once; all referenced labels exist (sec:ch6-role, sec:ch6-first-law, eq:xi-RNC, eq:RNC, ch:massless-tensor and the rest).
- ass:EE (ch06 L70–83) is untouched. No status, priority or completion label changes; no closure claim.
- CRLF is preserved.
- Use sites: my grep finds exactly the 10 edited lines (appB L142; ch06 L161, 173, 228, 246, 399; ch07 L192, 217, 269), plus ch07 L179 eq:deltaA. eq:deltaA is a different bound and is not edited (see follow-up R8). appH has no O(ℓ³) occurrence.
- appH L4196, which reduces an integrated identity to a pointwise tensor equation, needs o(ℓ⁴). This package supplies that (attestation pass 2, F1).

**Corrected snippets.** I test-compiled them out of repo (scratch only). CERT PASS, 0 overfull boxes. Test-build hashes for reference only: ch06 54ae3e86… / 22842 B, ch07 95524cc0… / 20739 B.

## Findings

**F1. Major (tier).** Location: E4 (last sentences), E5, E6, E10.
- **Finding.** E4 correctly says the O(ℓ⁶) remainder is derived only for conformal matter, and that for non-conformal matter "the remainder is not of this form". But E5 and E6 then state ass:EE (eq:first-law-zero) and prop:ward with an O(ℓ⁶) remainder for every block. thm:mT applies prop:ward (its Hypothesis 4) to the tensor block, and ch17 L131–133 says that block is not conformal and that conformal-only results must be flagged. So for the tensor block, the O(ℓ⁶) remainder is part of what ass:EE in the form of prop:ward posits. It is not derived, and the text does not say so. E10's robustness sentence also silently assumes that the axis-dependent terms keep an O(ℓ⁶) remainder.
- **Required action.** Make the following edits exactly (the corrected snippet below has the text). They add no new physics and only state the existing content of Hypothesis 4.
  - E4: append one sentence after "…recorded in Section~\ref{sec:ch6-role}."
  - E10: insert the clause "while the other terms keep an \(O(\ell^6)\) remainder".

**F2. Minor.** Location: first sentence of E4, with E1.
- **Finding.** eq:HD-boost is an operator statement. "Orders in ℓ in eq:HD-boost … are absolute at fixed variation" applies a variation statement to a formula that contains no variation. The curved-background caveat is already in E4 and E2 points to it, which is enough.
- **Required action.** Reword the sentence to cover "the first variation of eq:HD-boost" (snippet below).

**F3. Major, pre-existing, PRIOR-CLAIM-ERROR. Routed as a separate item; it does not block this package.** Location: ch07 eq:deltaA-G (L182–203), Remark L319–326, Exercise 4 L440–445.
- **Finding.** For h = T (eq:h-is-T with ψ fixed, T traceless), G⁽¹⁾_uu = −½E_uu, which I verified. With the δA|_V law (Jacobson eq. 7), κδA|_V/(8πG_eff) = +(κ/60G_eff)ℓ⁴E_uu = +(1/16πG_eff)∫dΣξE. eq:deltaA-G instead writes −∫dΣξE. The ratio is −1/(16πG_eff) in both sign and normalisation. It is also dimensionally inconsistent for a canonically normalised T with h = T.
- **What is wrong.** The text calls eq:deltaA-G "Jacobson's geometric identity" and says it is "imported from the geometry of small diamonds". As a geometric statement for h = T, that is false. thm:mT stays formally conditional, because Hypothesis 6 takes eq:deltaA-G as written, and the Remark already says the coefficient equality is "part of the content of Hypotheses 5 and 6 as written". But the description of Hypothesis 6 as a geometric identity is wrong. After this package, E4 displays the correct δA|_V law two chapters earlier, which makes the conflict visible.
- **Why route rather than repair here.** The correction needs a choice: the normalisation h = c·T versus the normalisation of T^op, or restating Hypothesis 6 as a posited coefficient. That choice is mathematics for the researcher, not a one-clause note. E7 and E8 only change the remainder and the RNC wording and add no new false assertion.
- **Action.** Open an M3 correction item (follow-up R1).

**F4. Minor, pre-existing.** Location: ch06 eq:vol-exp L103–107.
- **Finding.** The geodesic 3-ball volume is V = (4π/3)ℓ³ − (4πℓ⁵/15)(R_Σ/6) + O(ℓ⁷), with R_Σ = R + 2R_uu at K = 0. This agrees with Jacobson eq. (3) and with the pack's E1 check. So the isotropic coefficient is 1/6 if the "anisotropic" term is R_uu/3, or 1/12 if it is the traceless part S_uu/3. It is never 1/3. The absolute orders used by E4, Exercise 1 and appB L159–161 are unaffected.
- **Action.** Route as a follow-up (R2). It is not in this package: the coefficient feeds no order statement here, and the smallest text rule applies.

**F5. Minor, pre-existing.** Location: ch06 L149–150 and L169–170, appB L145, ch02 L443–444.
- **Finding.** "Exact only for free fields in Rindler space" understates Bisognano–Wichmann, which holds for the wedge vacuum of any Wightman QFT. appB L120–130 already states it correctly.
- **Action.** Wording follow-up (R3).

**F6. Minor, pre-existing.** Location: appG L5–6 and L46–48.
- **Finding.** These lines call δS_D = δ⟨H_D⟩ "the equilibrium condition". In ch06 that relation is the first law, and equilibrium is δS_D = 0.
- **Action.** Wording follow-up (R4).

## Scope of what is established
- **Established, about Minkowski.** For first-order smooth variations about Minkowski, both terms of eq:first-law are O(ℓ⁴). eq:ball-moment holds with an O(ℓ⁶) remainder and no odd powers. δA|_V = −(4π/15)ℓ⁴δG_uu + O(ℓ⁶), with leading term as in Jacobson eq. (7). The additive O(ℓ³) remainders were materially false.
- **Conditional.** The O(ℓ⁶) remainder of the first law holds for conformal-form matter. The first law itself, ass:EE and prop:ward stay PROGRAMME-CONDITIONAL. For the non-conformal tensor block, the O(ℓ⁶) form, up to an axis-independent scalar term, is posited through Hypothesis 4 (F1).
- **lem:point.** The repaired proof is a valid derivation from eq:mass-identity with an O(ℓ⁶) remainder. thm:mT's conclusion is unchanged and it remains a compatibility statement.
- **Still open.**
  - The remainder order about curved backgrounds.
  - The non-conformal first law (Jacobson's conjecture).
  - Problem B's missing step. Problem B remains OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL.
- **Avenues favouring the infrared derivation (ranked).**
  1. The F3 normalisation repair. Whether E cancels in the ward identity for correctly normalised h(T) decides whether thm:mT's cancellation survives as geometry rather than as a posit.
  2. Body-verified operator content of the tensor block (Casini–Galante–Myers ℓ^{2Δ}, Speranza ℓ⁴ log ℓ). If no relevant scalar with Δ < 2 couples, the axis-difference argument covers the generic case.
  3. The parity of the approximate-CKV corrections about curved backgrounds.

## Recommended disposition
Revise. Round 2 should apply exactly the F1 and F2 snippets below through the generator, with a new edits file, a new POST and a new certificate, and leave everything else byte-identical. No other changes are requested. Integrator instructions will be issued on the round-2 ACCEPT.

**Ranked follow-ups from the five attestations, grouped:**
1. **R1: M3 PRIOR-CLAIM-ERROR (F3).** ch07 eq:deltaA-G sign and normalisation, the L182–203 "geometric identity" wording, Remark L319–326, Exercise 4.
2. **R2: coefficient fixes.**
   - ch06 eq:vol-exp R/3 (F4).
   - appH L1514–1519: the dΓ_F product defect, carried, author-queued.
   - appH L7285: missing |q|² factor in G (pass 4 F2).
3. **R3: tier and wording.**
   - Bisognano–Wichmann "free fields" at ch06, appB and ch02 (F5).
   - appG "equilibrium condition" (F6).
   - Carried C3 (ch12 thm:Leff unconditional; appJ; ch18 L23–24).
   - Carried C9 (ch02 L454–458, ch09 L179 and L387–388, ch12 L398–400, appE L15–17).
4. **R4: carried mathematical items.**
   - C1: ch07 eq:FP-gauge and residual count, ch05 eq:tt-gauge (transverse ξ only).
   - C4: ch04 L262–264.
   - C5: ch05 eq:psi-h normalisation.
   - C6: ch10 eq:diagonal v⁻¹.
   - C7: ch13 L300–301.
5. **R5: rule-7 sourcing (C8).** appI L32–35 and L47–48; appK L60.
6. **R6: status-sentence hygiene, record-level, no label change.**
   - appH L893: add the qualifier "for the matrix-derived label".
   - Missing scoped closers at appH L3924, L4097, L5044, L5208, L5240, L5721, L5967, L7220, L7238, L7261, L7282.
   - Sentence fragments at L6412–6413 and L8692–8693.
   - appH L5111–5112: "frame" should be "composite".
   - appH L2795–2804: proper-time-limit scope sentence (optional).
7. **R7: author-only label questions.**
   - Problem H priority qualifier: ch17 L521 versus appH L7928.
   - G: ch17 L475 versus appH L7717.
8. **R8: typography, cross-references, hard-coded numbers.**
   - C10–C13.
   - appH L1710 and L1726 (\mathrm n).
   - bib `Jacobson2016`: add `doi = {10.1103/PhysRevLett.116.201101}` and `eprint = {1505.04753}`.
   - ch07 L179 eq:deltaA: the meaning of its O(ℓ³‖T‖) bound is unspecified, because a geodesic-sphere displacement enters at O(ℓ²). Low priority. I record it, I have not adjudicated it.

## Corrected snippet
No extra assumptions; this only makes the existing Hypothesis 4 content explicit. The scratch build passed the certificate with 0 overfull boxes.

**E4, F2: replace the first sentence with**
```latex
Orders in \(\ell\) in~\eqref{eq:first-law},
\eqref{eq:first-law-zero} and the first variation
of~\eqref{eq:HD-boost} are absolute at fixed variation, as
in~\eqref{eq:vol-exp}.
```

**E4, F1: replace the closing two lines `form, and~\eqref{eq:first-law} is the conjecture recorded in` / `Section~\ref{sec:ch6-role}.` with**
```latex
form, and~\eqref{eq:first-law} is the conjecture recorded in
Section~\ref{sec:ch6-role}. For the tensor block, which is not
conformal, this remainder is therefore not derived: there the first
law~\eqref{eq:first-law} with an \(O(\ell^6)\) remainder is part of
what Assumption~\ref{ass:EE}, in the form of
Proposition~\ref{prop:ward}, posits.
```

**E10, F1: replace `for non-conformal matter in Section~\ref{sec:ch6-first-law}, the` / `difference` with**
```latex
  for non-conformal matter in Section~\ref{sec:ch6-first-law}, while
  the other terms keep an \(O(\ell^6)\) remainder, the difference
```

Relevant paths:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\267-ch06-first-law-remainder-order\proposal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\267-ch06-first-law-remainder-order\edits_r1.txt`
- `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk267\manifest-sha1.txt`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk_check.py`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\post.py`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\fix.py`
