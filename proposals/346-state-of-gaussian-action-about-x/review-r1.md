All verification is complete. The certificate re-run is byte-identical to the persisted output (sha1 `b933a6c4b9c81384ca21ae3a2b3e95143e134d02` both sides). Here is the full review.

VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/1

## Verdict

The core package (R1–R5: exact reduction, ε-polynomial structure, plane-wave data and state recursion, covariance mechanism, gauge-variation identity) is sound and independently verified twice on off-default witnesses, but the payload text contains one false clause (payload L29–31: "with the gauge directions in its kernel") that must be corrected before integration.

## Source reading

**digest + targeted reads — NO full scan was performed** (grounds in the Scan ruling section below). Digest compact, `dirty-chapters: yes` (expected, author-commits model); live PRE pin re-verified: `chapters/appH-microscopic-proofs.tex` sha1 `3254a1a4e25bb9b0fe9a03922bc2403126744d1b`, 1,854,298 B, 11,468 lines. Read in full this session: appH L11–24 (Problem A ledger label), L1350–1374 (S₂ record L1359–1363, gauge-direction record L1365, gauge-term cancellation L1366), L2330–2509 (weights paragraph incl. cancellation L2341 and kernel record L2358; Faddeev–Popov paragraph incl. D_X L2386, positivity L2402, det′ L2406–2408, off-shell L2410; replica-data paragraph incl. kernel/covariance record L2451, K_w L2488), L2573–2627 (plane-wave data L2580–2584 with D_x=LΠ, off-shell note L2619). Read before this session: all package files (proposal-r1.md, verify_346_r1.py, make_payload_346_r1.py, payload_src_346_r1.tex, persisted outputs), ch17-agenda.tex L680–759 (sec:ch17-done), reports/ledger.md L11180–11239 (343 bookkeeping, 2026-12-31 rescission block, 344 record ordinal 241, 345 record ordinal 242), the 345 gatekeeper review (full), MILESTONE.md, scratch/digest.md, scripts/payload_kit.py. No unreadable files. The foreign untrusted `proposals/344-.../verify_A_cut.py` was not run.

## Claim under review

Proposal 346 r1 (ordinal 243): the formal state data of the Gaussian action about the dressed coordinates X — kernel Q_X — to second order in ε with an all-orders recursion, in the constant-θ₀ Darboux class (Euclidean section, constant nondegenerate θ₀, diagonal weights w, background gauge term about X, ξ=1, Weyl calculus of the constant block x). Five claims R1–R5 plus explicit P₁/P₂, plane-wave data, recursion, covariance, gauge-variation identity. Target: avenue 1 of the 345 review, gating upstream item of route-(b) sub-problem 1 of Problem A ("constructing that algebra on nonconstant backgrounds, with its slice, canonical momenta, **state** and centre", appH L4162–4164).

**Problem A current status (verbatim, appH L16–17):** `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` Status: OPEN. Priority: CRITICAL PATH. The proposal's classification (PROGRAMME-CONDITIONAL formal data, not the state clause, no label change) matches the sources; Chapter 17 `sec:ch17-done` requires A, B, C, D1, E, F, G-derived, N DERIVED for the matrix-derived label, with A and E not in the sequenced list.

## Checks performed

**Reproduction pack (all three commands re-run by me; all invariants matched):**
1. `python -u -I proposals/346-state-of-gaussian-action-about-x/verify_346_r1.py` — re-run byte-identical to persisted output (sha1 `a61a50fb…`, 218 lines): 194 checks, 194 PASS, 0 FAIL, `ALL CHECKS PASS`, exit 0, ≈78 s; every positive control fires. Count reconciled by hand: T0 32 + T1 9 + T1b 2 + T2 103 (2D 33 + 2×35 4D) + T3 12 + T3b 2 + T4 2 + T5 2 + T5b 30 = 194; 41 teeth, all firing.
2. `python -I proposals/346-.../make_payload_346_r1.py` — re-run byte-identical: GENERATE OK; guards CLEAN; all 22 CTRL controls FIRED; PRE pin `3254a1a4…`/1,854,298 B verified live; INS 5,234 B (103 CRLF); anchor unique at PRE L4152 → POST L4255; splice sha1 `7501a3802a6b64f01094e13ac16ba4f248acd51e` = POST pin; PRE+INS=POST (1,854,298+5,234=1,859,532 ✓).
3. `python -I scripts/payload_kit.py cert …` (out-of-repo scratch) — re-run by me this session: **CERT PASS**, output byte-identical to persisted `output_cert_346_r1.txt` (sha1 `b933a6c4b9c81384ca21ae3a2b3e95143e134d02` both sides): rc=[0,0,0,0], 726 pages, 0 undefined citations/references/multiply-defined, Overfull hbox total 1 / **>2.0pt 0** / max 0.245pt, both probes found (1/1), `git diff --check` rc=0, trailing-space control FIRED, scratch trees removed. No DEAD control, no CERT FAIL, no hash mismatch. Right-margin compliance confirmed (0 new overfull above 2pt).

**Independent re-derivation (mandatory; done, not delegated):** I wrote and ran `scratch/gk346/gk346_rederive.py` (output: `scratch/gk346/gk346_rederive_output.txt`, sha1 `3b3847c3…`, 89 lines) — **62/62 PASS, exit 0** — in my own formulation (exact Q(i) star algebra on polynomial symbols with ε-degree tracking, Fraction matrix module, sympy terminating-series plane waves), with witnesses **off all pack defaults**: θ₀^{01}=2; θ₀^{02}=θ₀^{13}=1; θ₀^{03}=θ₀^{12}=1; w≠δ everywhere ((3/2,5/4), (2,1,3,1), (1,2,1,3), (3,1)); profiles to degree 3; counterexample u=y₀⁴ (degree 4); Cayley-transform rational orthogonal U (not Givens); 4×4 matrices (pack: 3×3); seed 314159. Coverage: S0 star self-tests incl. corpus L3713 convention [y^μ,f]_⋆=i(θ₀∂f)^μ and associativity; C1 reduction wiring D+(G*Ga)=P_X on 3 witnesses + wrong-sign tooth, Darboux c=0 and P_X=weighted Laplacian (gloss clause 1 TRUE), cyclicity quadratic-form identity Σw_kw_lTr(a_k[X_k,[X_l,a_l]])+Tr(G(a)²)=0 on random Hermitian and non-symmetric matrices + sign tooth; C2 P₃≡0 exact, c-decomposition, sandwich sign z^{lk}−z^{kl}=+(θ₀^TFθ₀)^{lk} with wrong-orientation tooth, explicit P₁/P₂ matching payload L47–55 with dropped-potential and wrong-index (φ_k vs φ_l) teeth; C3 plane waves ad_{y^l}e^{ik·y}=p_le^{ik·y}, p=−θ₀k, P₀E=L(k)E, L(k)=kᵀK_wk, K_w symmetric positive definite; C3mode exact mode algebra (P_y acts as L(q)≠0 on gauge directions; D_y annihilates them) on 3 witnesses; C4 recursion P_XQ_X=1 through O(ε⁴) + explicit Q₁/Q₂ + no-P₂ tooth; C5 covariance under Cayley U in both [X,X] and c forms + un-conjugated-c tooth; C6 R5 identity on 3 witnesses + wrong-term-sign tooth + Darboux record D_y(T_yu)=0 (corpus L1365/L2358 re-derived); C7 gloss refutation (below); C8 off-shell biconditional both directions (F≠0 ⇒ nonzero O(ε) part of c; A=dχ ⇒ sand≡0, c=O(ε²)). Hand re-derivations corroborating: sandwich index algebra; R5 via the Jacobi chain [X_l,[X_k,u]]=[[X_l,X_k],u]+[X_k,[X_l,u]]; cyclicity identity Tr(a_k[X_k,[X_l,a_l]])=−Tr([X_k,a_k][X_l,a_l]); plane-wave mode algebra; byte arithmetic.

**Payload/text chain:** anchor unique (generator assert + my re-run); splice reconstruction byte-identical; INS CRLF accounting 5,129 B LF source + 103 CR + 2 B trailing blank = 5,234 B ✓. **Claim-classification audit:** formal identities only; no existence/convergence/positivity/self-adjointness claimed (payload L15–18); kinetic-sign datum (appH L4184–85) untouched; 345 boundedness sentence (L4144) not contradicted — the payload's own scope sentence (L93–99) preserves all five non-constructions (prepared state, electric centre, Presentation-A algebra, cut, identification) and `ass:dictionary` not derived. **Label/scope audit:** no label change; closing line matches appH L16–17 exactly; single `\ref{ass:dictionary}` (defined ch03-matrix-action.tex:362, verified); no new labels; no process language; ASCII/CRLF/no-BOM guards CLEAN. **Literature:** none cited (internal corpus derivation); SME scout weighing consistent.

## Findings

**Finding 1 — MAJOR (blocking for integration as-is; correction is text-only).** Location: `payload_src_346_r1.tex` L28–31 (the spliced paragraph; NOT in the proposal's R1 bullet, which is clean). Finding: the clause "for a Darboux tuple \(c^{lk}=0\) and \(P_X\) reduces to the weighted Laplacian \(\sum_lw_l\,\mathrm{ad}^2_{X_l}\), **with the gauge directions in its kernel**" is false in its second half. Reason: the corpus kernel record (appH L2358, L1365) places gauge directions in the kernel of the recorded S₂ operator **D_x** (with middle term): (D[x,u])_k=[Σw_l[x_l,[x_l,x_k]],u]=0 at stationary points; the **reduced** operator P_x = D_x − (middle term) does not annihilate them — on plane waves the middle term acts as −L on gauge directions, so P_x(T_xu)=L(q)·T_xu with L(q)=qᵀK_wq≠0 (and D_x=LΠ with Πp=0, L2582–2584; cf. M_{x,x}=−Δ_K positive L2402, det′ on the complement of range T_X L2406–2408). Machine-verified refutation (my C7/C3mode): 2D θ₀^{01}=1, w=δ and w=(3,1), X=y, u=y₀⁴: (T_yu)₁=−4iy₀³, (P_yT_yu)₁=+24iy₀≠0, while D_y(T_yu)=0. The pack does not test this clause (T1 checks only c=0 and the reduction), and the payload contradicts itself: its own R5 says (D_XT_Xu) "vanishes for a Darboux tuple" — about D_X, not P_X. Required action: apply the corrected snippet below (option (a) or (b)), regenerate the payload, re-run guards + certificate. The first clause (P_X = weighted Laplacian at Darboux) is true (my C1b) and may stay.

**Finding 2 — MINOR (record-only).** `verify_346_r1.py` L179 comment says "random rational profiles, degree <= 3" but the code (L184, `for deg in range(0, 3)`) generates degree ≤2; the proposal body (L286–287) correctly says ≤2. Fix the comment in round 2; no manuscript impact.

**Finding 3 — MINOR (record-only; verified correct as stated).** Proposal L248 "INS 5,234 B" vs on-disk `payload_src_346_r1.tex` = 5,129 B (LF, 101 lines, no trailing newline): 5,234 B is the CRLF-normalized insertion (5,129+103 CR+2 B blank line), which is what enters the file — the accounting is correct. Suggest a one-line note in the round-2 proposal so future byte audits do not read the 105 B delta as drift.

## Scan ruling (both parts, explicit)

**(i) Protocol 3(c): NOT engaged.** The payload is a single additive scoped paragraph: no definition, assumption, scope statement or status passage is changed; no new label is introduced (one existing `\ref{ass:dictionary}`); every existing sentence is kept; Problem A's status is recorded unchanged, matching appH L16–17 verbatim. Same profile as the accepted 344/345 scoped paragraphs.

**(ii) Protocol 3(a): the literal full-scan debt pinned at ordinal 238 is UNDISCHARGED, and ordinal 243 would be the fifth integration since the pin. Ruling: the carried-debt precedent governs; this review performed NO full scan — digest + targeted reads only, as explicitly disclosed above.** Grounds: (1) the scan-mechanism question (a chunked-scan agent or substitute protocol vs. in-review full scan) is an open author question explicitly preserved by the 2026-12-31 rescission record (ledger L11190–11200); (2) the 344 (ordinal 241) and 345 (ordinal 242) gatekeeper reviews carried the same debt with the same disclosure; (3) a true full scan of the current manifest (~30 files, ~2.3 MB of TeX; appH alone 1,854,298 B / 11,468 lines) cannot physically be completed inside one review window — two output-limit truncations during this very review illustrate the constraint; (4) no other protocol-3 trigger fires (no milestone verdict, no 3(c) change). **Escalation for the orchestrator/author:** the debt is now at five items; the mechanism question should be resolved before the next integration, since the next 3(a) boundary is approaching.

## Scope of what is established

- **DERIVED (formal operator identities on the polynomial symbol class; machine-checked twice — pack 194/194 and my 62/62 on off-default witnesses):** R1 exact reduction (central part drops; P_X in c-form); R2 ε-polynomial structure (P_X=P₀+εP₁+ε²P₂ exactly, P₃≡0), c-decomposition, sandwich identity with the sign pinned (+θ₀^TFθ₀), explicit P₁ (Laplacian cross term + field-strength potential −2iΣw_l[(θ₀^TFθ₀)^{lk},·]_⋆ in the K_w-sandwich class) and P₂; R3 plane-wave data (p=−θ₀k, L(k)=Σw_lp_l²=kᵀK_wk) and the formal state recursion Q_n=−Q₀(P₁Q_{n−1}+P₂Q_{n−2}) with Q₀=P₀^{-1} (convergence **not** claimed); R4 exact term-by-term covariance mechanism (every unitary); R5 exact gauge-variation/off-shell identity (pure Jacobi; vanishes for Darboux tuples; O(ε) for dressed X with F≠0, iff).
- **FALSE (refuted, must not be integrated):** the kernel-gloss clause "with the gauge directions in its kernel" (Finding 1). The true statements: gauge directions lie in ker D_X (corpus L1365/L2358, re-derived by me); on plane waves they are eigenvectors of P_y with eigenvalue L(q)≠0; the kernel structure of the gauge-fixed determinant is implemented by D_x=LΠ and det′ on the complement of range T_X (L2406–2408, L2582–2584).
- **Consumed as established corpus records:** S₂ reduction and gauge-term cancellation (L1359–1366, L2341), kernel record + covariance (L2451), plane-wave data (L2580–2584), Darboux kernel record (L1365/L2358) — the last re-derived at identity level in my checks.
- **PROGRAMME-CONDITIONAL.** This is formal state-ingredient data for route-(b) sub-problem 1; it is not the state clause, constructs no algebra, no identification, no prepared state, extends no centre, derives no critical-path target and closes no missing step. Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change proposed or made.
- **Ranked avenues (relaxations that could still favour the infrared / full-GR derivation):** (1) **correct the clause and integrate at ordinal 243** — most promising immediate step; 346 is the gating upstream item of route-(b) sub-problem 1, and the chain is blocked on a clean text; (2) **assemble the Presentation-A algebra** on nonconstant backgrounds (340–345 slice/centre data + this state data) — the ingredient alone does not construct the algebra; (3) **analytic completion of Q_X** (existence/convergence/positivity of the resolvent series) — the weakest formal link, a genuine analytic step; (4) **error-controlled identification** (Missing-step L4164–4169) — the downstream gate for route-(b) re-derivation without `ass:dictionary`; (5) prepared-state identification (distinct frontier edge); (6) `ass:dictionary` itself (route (a), independent; the kinetic-sign datum L4185 remains a datum).

## Recommended disposition

**Revise, then integrate at ordinal 243** via the Research Decision Branch K=2 path (text-only correction; no new physics; no label/scope change): apply option (a) (recommended, smallest accurate record) or option (b) below to `payload_src_346_r1.tex`; regenerate the payload (byte surgery on the pinned source, preserving the auditable old bytes per the pinned-file convention); re-run the generator (guards CLEAN + all 22 controls) and the out-of-repo certificate (valid for the new POST sha1); fix the verify-script L179 comment; persist round-2 files per the 344 precedent. Do not integrate the current payload as-is. The option choice (deletion vs. re-anchoring) is the researcher's call — `RESEARCHER-DECISION`.

## Corrected snippet

No new physics, no new assumptions; option (b)'s clause is a restatement of appH L2358 and of the payload's own R5.

Current payload text (L28–31):
```latex
The central part of \([X_l,X_k]\) drops from the commutator, so \(c^{lk}\)
carries the noncommutative defect; for a Darboux tuple \(c^{lk}=0\) and \(P_X\)
reduces to the weighted Laplacian \(\sum_lw_l\,\mathrm{ad}^2_{X_l}\), with the
gauge directions in its kernel.
```

**Option (a) — minimal deletion (recommended):**
```latex
The central part of \([X_l,X_k]\) drops from the commutator, so \(c^{lk}\)
carries the noncommutative defect; for a Darboux tuple \(c^{lk}=0\) and \(P_X\)
reduces to the weighted Laplacian \(\sum_lw_l\,\mathrm{ad}^2_{X_l}\).
```

**Option (b) — re-anchor the clause to the true record:**
```latex
The central part of \([X_l,X_k]\) drops from the commutator, so \(c^{lk}\)
carries the noncommutative defect; for a Darboux tuple \(c^{lk}=0\) and \(P_X\)
reduces to the weighted Laplacian \(\sum_lw_l\,\mathrm{ad}^2_{X_l}\), while the
gauge directions lie in the kernel of the recorded \(S_2\) operator \(D_X\)
itself, as the identity below records exactly.
```

Either correction keeps the paragraph's boundedness and scope sentences unchanged and introduces no new label, math display or inline-math length risk (the certificate must still be re-run for the new POST).

---

Evidence files (absolute paths): `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk346\gk346_rederive.py`, `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk346\gk346_rederive_output.txt` (62/62 PASS, sha1 `3b3847c31fcf2e4b4627407eff7fddd10cb8ad56`), `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk346\gk346_cert_rerun.txt` (byte-identical to `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\346-state-of-gaussian-action-about-x\output_cert_346_r1.txt`, sha1 `b933a6c4b9c81384ca21ae3a2b3e95143e134d02`).
