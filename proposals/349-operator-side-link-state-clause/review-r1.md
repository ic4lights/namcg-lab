VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/3

## Verdict

The mathematics is sound and the reproduction pack reproduces exactly, but three statements over- or under-specify their hypotheses: the declared class points at a corpus record that does not exist (payload line 6), the affine subclass — which lies inside the declared class and is the pack's own check G3 — falsifies the unqualified "T_1 is unbounded" / "no finite relative bound" at lines 55 and 57–58, and line 74–75 reads as contradicting the paragraph's own S2 and the integrated sentence at appH L4472. All three are one-clause fixes needing no new physics.

## Source reading

**Digest + targeted reads.** No full scan was performed.

Digest status: `scratch/digest.md` fresh — head `6c47888f70b0b5409207c28ce6b3ea5617a405a1`, tree-hash `b8798ded822dbfac`, chapters-hash `e4b673dd7a2e2a13`, `dirty-chapters: no`, 30 files, appH 11,808 lines, no duplicate labels. Because `DIGEST CURRENT` is not evidence of freshness on this tree, I re-hashed every pin I relied on rather than trusting the digest: `chapters/appH-microscopic-proofs.tex` PRE = 1,874,194 B, sha1 `dcab5d3544d8f5c7686ae089a3576b635382bc44` (matches the pack and `reports/ledger.md` L11309); `proposals/349-.../proposal-r1.md` = 74,276 B, sha1 `f2e8e2b85ccfa5788601bcba509d0e98c21ce799`, 1,177 lines, LF, no BOM. No file was unreadable.

Read in full: the Problem A ledger label (`chapters/appH-microscopic-proofs.tex` L12–24); the recorded `P_X`, `c^{lk}`, sandwich identity, `P_0/P_1/P_2` and plane-wave data (L4132–4296); the integrated 348 state-clause paragraph and its target/closer/anchor (L4360–4529, including L4430–4475 and the `\paragraph{Missing step.}` at L4492); the Kato–Rellich passages at L6330–6359, L6425–6484 and L11090–11119; `chapters/ch17-agenda.tex` L384–413 (`sec:ch17-done` Problem A item) plus the L688–693, L713–767 passages on the matrix-derived label and the critical-path enumerate; `reports/ledger.md` tail (Counters at **L11309**, record L11301, round-2 MINOR L11303, ranked avenues L11305, standing caveat L11307); `reports/graph/frontier.yaml`; `MILESTONE.md` in full; `proposals/349-.../proposal-r1.md` in full; `payload_src_349_r1.tex` in full; `verify_349_r1.py` (harness, CLASS note, groups A–H); `proposals/348-.../review-r2.md` and `verify_348_r1.py` L838–876, `payload_src_348_r2.tex`.

**Full-scan answer, explicitly.** Not mandatory, and I did not perform one. The payload is additive: it changes no definition, no assumption, no scope statement and no status passage, so protocol 3(c) does not fire; `reports/ledger.md` L11309 pins the next literal 3(a) boundary at ordinal 248, so proposed ordinal 246 is not a boundary. **And S4 does not require qualifying or correcting integrated text**, so no scope-adjacent change is forced and no full scan should be arranged on that ground. Both conclusions of appH L4472–4473 ("so \(P_1\) is unbounded on \(L^2\) and the operator-norm Neumann criterion is unavailable") survive: S2 now *derives* the first, and S3's fourth statement independently supports the second. The rewording that MAJOR 2 requires is payload-side, not corpus-side.

One pre-existing documentation gap to surface to the author, **not** a finding against this package and **not** a correction I propose: the integrated sentence at appH L4464–4468 writes \(\sigma_{P_1}(y,k)=e^{-\mathrm ik\cdot y}P_1e^{\mathrm ik\cdot y}\) without recording that \(P_1\) has been reduced from the label-indexed \((P_1\phi)_k\) of appH L4199–4201. That presumption is silent in merged text; 349's payload line 6 makes it explicit but points at the wrong place (MAJOR 1). Re-anchoring L4464–4468 would be a change to integrated text in the Problem A section and would warrant a full scan; it is out of scope here.

## Claim under review

**Proposal 349, round 1.** Head edge `A.beyond-first-order-algebra-all-orders`, rank 1, state token `attempted-open` (confirmed in `reports/graph/frontier.yaml`). Route (b) sub-problem 1: the operator-side link of the Problem A state clause. Proposed integration ordinal 246.

The package claims four established statements plus one bounded negative:

- **S1** — the Moyal commutator truncates exactly for \(\deg a\le2\): \([a^l,\phi]_\star=\mathrm i\theta_0^{mn}(\partial_ma^l)(\partial_n\phi)\), \([y^l,\phi]_\star=\mathrm i\theta_0^{ln}\partial_n\phi\); hence \(\mathrm{ad}_{y^l}\) is constant-coefficient first order and \(P_0=\sum_lw_l\,\mathrm{ad}^2_{y^l}\) has symbol \(L(k)=k^TK_wk\).
- **S2** — the concentration step, derived: with \(\phi_t(y)=\phi(y-tv)\) and \(D_v=\sum_{bn}(\partial_vq_{bn})\partial_b\partial_n+\sum_b(\partial_vr_b)\partial_b\), exactly \(P_1\phi_t=(P_1\phi+t\,D_v\phi)_t\), so \(\|P_1\phi_t\|\ge t\|D_v\phi\|-\|P_1\phi\|\) and \(P_1\) is unbounded at a rate linear in \(t\) whenever \(D_v\phi\ne0\).
- **S3** — the obstruction sits on the composition: \(T_1\phi_t=(T_1\phi+t\,P_0^{-1}D_v\phi)_t\); \(P_1\) admits no finite relative bound; and \(P_2\phi_t=(P_2\phi+t\,D_v^{(2)}\phi+\tfrac{t^2}{2}Q_{vv}\phi)_t\), so whenever \(Q_{vv}\phi\ne0\) the operator-norm Neumann criterion fails for every \(\epsilon\ne0\).
- **S4** — the affine subclass separates the two conclusions: \(P_1\) unbounded (degree-two homogeneous multiplier \(k^TM_1k\)) while \(T_1=\pi_1(k)/L(k)\) is bounded and \(\epsilon S_1+\epsilon^2S_2<\lambda_{\min}(K_w)\) is available.
- **Bounded negative** — no finite relative bound for \(T_1=P_0^{-1}P_1\), hence the analytic-perturbation relative-boundedness hypothesis is unavailable *for this decomposition*.

Still open, per the package: the resolvent series beyond the affine subclass.

**Original target, verbatim from the problem-ledger appendix** (`chapters/appH-microscopic-proofs.tex` L15–24):

> **Ledger label.**
> Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
> Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item
> of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}
> derived, or the chains of the other critical-path problems re-derived
> without invoking it. Neither is achieved; the general
> matrix-to-modular map, a sub-problem of the second for the chains
> that use the algebra of Definition~\ref{def:rhoD}, remains unproved. A scope-limited Presentation-B model may retain
> Assumption~\ref{ass:dictionary} and claims no derivation from the
> matrix model.

Matching Chapter 17 passage (`chapters/ch17-agenda.tex` L387–388): "*Problem A: the infrared dictionary.* \emph{OPEN; CRITICAL PATH for the matrix-derived label.}" with L408–409 "neither step derives Assumption~\ref{ass:dictionary}".

`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` Nothing in this package changes that, and I have not changed it. The payload's closer (lines 86–88) restates all three components verbatim, and proposal L937–938 records "None. Problem A stays **OPEN**, **CRITICAL PATH for the matrix-derived label**, completion **PROGRAMME CONDITIONAL**."

## Checks performed

**Reproduction pack — all five steps re-run capped (5 min default, 10 min max), every one rc=0, every quoted invariant reproduced byte-for-byte.**

| Step | Result |
|---|---|
| `python scripts/payload_kit.py selftest` | `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`, 0.3 s |
| `make_payload_349_r1.py` | `GENERATOR PASS`; controls fired **61**, dead **0**; PRE/INS/POST pins matched; `POST arithmetic: 1874194 + 5008 = 1879202 OK; slice-recomputed POST identical`; wrote `appH-spliced-349-r1.tex` (1,879,202 B, sha1 `e8f4b9cd317ff5465cfd6e12360a5895a72d8105`), 0.8 s |
| `verify_349_r1.py` | 61 checks/controls, **0 failures**, 100.2 s, `RESULT : ALL CHECKS AND CONTROLS PASS` |
| `diag_349_e5.py` | failures 0, 68.3 s; max EXP–DIR gap 1.944e-12; t=6 residual 7.546e-06 with WRAP 1.672e-06; t=5, 6 excluded as box truncation |
| `payload_kit.py cert …` (scratch dir `C:/Users/redgi/AppData/Local/Temp/namcg349certGK`) | `CERT PASS`, rc=[0,0,0,0]; undefined citations **0**, undefined references **0**, multiply defined **0**, bibtex warnings **0**; Overfull total 1, **> 2.0 pt: 0**, max **0.245 pt**; 732 pages; probes 3/1/1/1/1/123; `git diff --check` rc=0; trailing-space control FIRED; scratch trees removed True; 31.8 s |
| `patch_349_r1b.py` | `PATCH PASS`; every edit "ALREADY APPLIED"; three pins "pin value identical, no byte moved"; 0.2 s; live `chapters/appH-microscopic-proofs.tex` untouched (`dcab5d35`, 1,874,194 B) |

No DEAD control, no `CERT FAIL`, no hash mismatch. **Right-margin compliance verified by direct compile** in a scratch output directory: max Overfull 0.245 pt, zero boxes above 2 pt against the recorded baseline.

**Splice arithmetic re-derived independently, not accepted.** PRE 1,874,194 B sha1 `dcab5d35…`; INS 5,008 B sha1 `9842a5da…`; POST 1,879,202 B sha1 `e8f4b9cd…`; 1,874,194 + 5,008 = 1,879,202 ✓. I also re-derived the INS count from first principles: `payload_src_349_r1.tex` is 4,917 B, LF, 88 lines, **no trailing newline**; CRLF normalisation adds 87 bytes (5,004) and the canonical splice appends `\r\n\r\n` (+4) = **5,008** ✓. My first attempt at this gave 5,006 B because I assumed a trailing newline; the discrepancy was mine, and extracting INS directly from POST resolved it. Insertion point verified: the payload lands at spliced line 4581, immediately before `\paragraph{Missing step.}`, i.e. **inside** the Problem A section (L12–L4526, `\section{Problem B}` at L4527) ✓. Anchor exists exactly once.

**Vacuous-guard fix — confirmed real, not another vacuous guard.** The harness now carries
```python
def _isbool(cond):
    return isinstance(cond, (bool, np.bool_))
def ok(name, cond, detail=""):
    assert _isbool(cond), ("ok() condition is %s, not a bool: %s" % (type(cond).__name__, str(name)[:60]))
```
with the same assertion in `ctrl()`, and the tail `if FAILS: print("RESULT : FAIL"); sys.exit(1)`. I probed the code path in memory rather than writing a mutated COPY, to stay read-only; the probe exercises the identical guard. Results: a truthy **tuple** → `AssertionError: ok() condition is tuple, not a bool: probe-tuple`; a **list** in `ctrl()` → AssertionError; a **non-empty string** → AssertionError; `np.bool_(True)` → passes; a genuine `False` → records `[FAIL]` and appends to FAILS, and the tail exits 1. So the harness goes red end-to-end. The r1b diff also shows F5 inserted in its **fixed** form (`%` applied, condition `qvvS > 0.0 and qvvC == 0.0`), and F5 now prints **expanded** numbers: ‖Q_vvφ_S‖ = 823.1446 = 10651.5605 % of ‖φ_S‖ = 7.7279, constants 0.0.

**Independent re-derivation** (the pack accelerates verification, it does not replace this). All residual 0 unless stated; every check below is mine, on my own witnesses and parameter values, run off the pack's defaults.

1. \(\theta_0^2=-I\); \(K_w=\theta_0^TW\theta_0\) positive definite for positive weights (leading minors 3/2, 3/4, 15/4, 15/2; eigenvalues 0.5, 1.5, 2, 5 for \(w=(1/2,3/2,2,5)\)).
2. \([a^l,\phi]_\star=\mathrm i\theta^{mn}(\partial_ma^l)(\partial_n\phi)\) exact for \(\deg a\le2\) against the **raw** Moyal series to nmax=3, generic random-rational quadratic dressing, degree-4 field, 4/4 components.
3. \([y^l,\phi]_\star=\mathrm i\theta^{ln}\partial_n\phi\) exact on a degree-7 field at nmax=4, 4/4.
4. Positive control: a **cubic** dressing breaks the n=1 closed form on 3/4 components (the pack's A-CTRL reports 1/4 on its own witness — different dressing; the control fires).
5. \(P_0=-\sum_lw_l\theta_0^{la}\theta_0^{lb}\partial_a\partial_b\), constant coefficients, residual 0; \(P_0e^{\mathrm ik\cdot y}/e^{\mathrm ik\cdot y}=k^TK_wk\), residual 0 — matching appH L4213–4214 independently.
6. **Lemma A**: \(\partial_vq_{bn}\) degree [0], \(\partial_vr_b=0\); residual 0 exactly on degree-4 **and** degree-2 fields at \(v=(1/3,-1/2,2/5,1)\), \(t=3/7\). The trap is real: the unshifted form \(P_1\phi_t=tD_v\phi+(P_1\phi)_t\) is **nonzero** on the degree-4 field (residual \(19172\,y_0/1225+\dots\)) and zero on degree-2; adding \(y_0^2\) to \(q_{00}\) breaks it; negative \(t=-5/2\) with \(v=(1,0,0,-1)\) residual 0. This confirms payload line 38–40.
7. **Lemma D**: \(Q_{vv}\) 16/16 nonzero and all degree [0]; residual 0 on a degree-5 field at \(t=2\); omitting the \(t^2\) term gives a nonzero control; \(Q_{vv}\) annihilates constants; \(D_v^{(2)}\) coefficients are degree [1] (affine, **not** constant).
8. **The witness is in \(S_0\) exactly**, by three independent routes: \(\Delta_ye^{-|y|^2/2}=(|y|^2-4)e^{-|y|^2/2}\) and \(\Delta_kG=(|k|^2-4)G\), both residual 0; exact separable 1-D integrals \(A_0=\sqrt{2\pi}e^{-k^2/2}\), \(A_2=\sqrt{2\pi}(1-k^2)e^{-k^2/2}\), \(G=4\pi^2e^{-|k|^2/2}\) give \(\hat\phi\) residual 0 against \(-(2\pi)^2|k|^2e^{-|k|^2/2}\) with \(\hat\phi(0)=0\); and the 1-D marginal \(\sqrt{2\pi}(-k^2-3)e^{-k^2/2}\) is consistent with \(A_2-4A_0\). The bare Gaussian has \(\hat\phi(0)=(2\pi)^2\ne0\) in 4-D, so the \(S_0\) hypothesis is not vacuous and the witness is correctly chosen. (I first attempted a \(2^{13}\)-per-axis 4-D `meshgrid`, which requested 32 PiB; I abandoned it and replaced it with the exact separable Fourier proof above.)
9. **Affine subclass**: the sandwich \(z^{lk}-z^{kl}\) is CONSTANT (shift-invariance test) and ANTISYMMETRIC, confirming appH L4400–4401 and the pack's A0; raw-Moyal \(P_1e^{\mathrm ik\cdot y}/e^{\mathrm ik\cdot y}=k^TM_1k\) with \(M_1=\theta_0^T(Da^Tw+w\,Da)\theta_0\), residual 0; and \(k^TM_1k=2(\theta_0k)^Tw\,Da\,\theta_0k\), residual 0 — so appH L4394 and L4398–4399 are mutually consistent and there is **no factor-2 error**. \(M_1\) symmetric; \(\pi_1/L\) scale-invariant, residual 0.
10. **My own addition, not in the pack.** For \(\phi\in S_0\), \(\int P_1\phi\,dy=0\) and \(\int D_v\phi\,dy=0\): integrating by parts and using \(\deg q_1\le1\), \(\deg r_1=0\), \(s_1=0\) (pack B1), \(\partial_b\partial_nq_1\) and \(\partial_br_1\) are constants, and \(\int\phi=0\) by \(S_0\). Hence \(1/L\cdot\) of both is in \(L^2\) near \(k=0\) in four dimensions (\(|k|^2/(c|k|^2)^2=|k|^{-2}\), integrable), so \(T_1\) maps \(S_0\) into \(L^2\) and Lemmas B and D are \(L^2\) identities, not formal ones. See MINOR 5.
11. **My own addition, not in the pack.** \(Q_{vv}\equiv0\) identically on the affine subclass: for affine \(a\), \(\partial a=c\) constant, so \([a^l,[a^l,\cdot]]_\star\) has constant coefficients and \([a^l,a^k]_\star=\mathrm i\theta_0^{mn}c^l_mc^k_n\) is constant, making \(P_2\) constant-coefficient and \(\partial_v^2q^{(2)}_{bn}=0\). So S3's fourth statement and S4's "criterion is available" do **not** conflict. See MINOR 6.

**Corpus contradiction check (dispatch item 4, the highest-stakes item) — VERIFIED, S3 contradicts nothing integrated.** A grep over `chapters/*.tex` for `relatively bound|relative bound|Kato|Neumann` returns only appH L1062 (frame/collar uniform relative bounds), L6341, L6438, L6478, L6517 (a Dirac-type \(K_0\)/\(K_{\mathrm{prod}}\)/\(K_N\)/\(K_\Sigma\) near \(\Sigma\), with the edge estimate \(\|\chi r\nabla_uw\|\le C(\|K_0w\|+\|w\|)\) and "For \(\kappa\delta<\sqrt2-1\) the relative bound is less than one"), and L11107/L11109/L11129 (ladder Hamiltonian, where the relative-boundedness hypothesis is stated explicitly as a **supposition**, `\cite{Kato1966}`). No passage claims \(P_1\) is relatively bounded with respect to \(P_0\), and none claims the operator-norm Neumann criterion holds beyond the affine subclass — appH L4472–4473 already records it as unavailable. **The Kato–Rellich uses concern a different operator pair with the hypothesis stated, so S3 is consistent with the corpus.**

**The other five dispatch corrections — all verified.** (1) `reports/graph/frontier.yaml` line 1 **is** the comment `# Live attack plan (frontier)…`; the live counts are at `counts_note_post349`, line 83 (`gaps 13 | chains 13 | blocked 61 | attack ids 480 | closable 308`) ✓. (2) `reports/ledger.md` is 11,309 content lines and the Counters line is at **L11309**, not L11313 ✓ — and the stale "L11313" actually originates in the frontier record `next_candidate_proposal_349_adjudicated_post349`, not only in the dispatch. (3) appH L4466–4468 **does** already record the composition symbol \(\sigma_{P_1}/L\) ✓, so the proposal's disclaimer (correction 3) is right and payload line 7 needs qualifying (MINOR 1). (4) verified above ✓. (5) `proposals/348-.../review-r2.md` L92 **does** demote the ratios ("the five ratios are a numerical witness only") and adds that unboundedness "is established structurally from the symbol statements"; its L71(3) additionally names "the standard concentration argument" as what supports the inference and notes "the payload's 'for a sequence \(\phi_n\)' is the existential reading that unboundedness requires" ✓ — so S4 is narrower than "the integrated inference is wrong", exactly as the researcher said. (6) `scratch/digest.md` was stale and is now fresh ✓.

**Rule 7 (unsourced numbers).** A digit scan of `payload_src_349_r1.tex` shows every digit is structural (\(\theta_0\), \(\xi=1\), \(\deg a\le2\), \(n\ge3\), \(n=3\), subscripts 0/1/2, \(t^2/2\), \(\epsilon\ne0\), \(K_w\), \(M_1\), \(\pi_1\), \(S_1\), \(S_2\), \(\lambda_{\min}\)). **No measured number enters the payload** ✓, so special instruction 1 holds and no number is unsourced.

**Generator guards.** Inventory: the `closer` guard (×2) plus 18 bans (`packet`, `pursu`, `correction-term`, `new-label`, `cite`, `ass-derived-claim`, `process-as-proposed`, `process-researcher`, `always`, `never`, `trivial`, `obvious`, `novel`, `remarkable`, `breakthrough`, `hardcode-chapter`, `348-misstatement-degree-one`, `348-misstatement-linear-grow`), and `INJ_SRC` mutations including `closer` (`PROGRAMME CONDITIONAL.` → `PROGRAMME CONDITIONAL-ish.`) and `undefined-ref` (`ass:dictionary` → `ass:no-such-label`). All fired in the generator run; 0 dead ✓.

**Labels and references.** `\label{ass:dictionary}` at `chapters/ch03-matrix-action.tex:362`; `\label{def:rhoD}` at `chapters/ch06-entanglement-equilibrium.tex:176`. Both match the proposal's pin table, and the cert reports 0 undefined references and 0 multiply defined ✓. No hard-coded chapter numbers in the payload.

**Citations.** The payload contains **no** `\cite` (generator `ban:cite` fired; cert reports 0 undefined citations), so there is no new or changed BibTeX entry and no `citecheck.py` run was required by the package. I ran `python scripts/citecheck.py bib/namcg.bib Kato1966` anyway → `Kato1966 VERIFIED doi ok` (`bib/namcg.bib:1076`). Literature context, for the record: arXiv:1904.11065 (Pilipović & Prangoski, *Equivalence of Ellipticity and Fredholmness in the Weyl-Hörmander calculus*) and arXiv:1811.12566 (Chatzakou, Delgado, Ruzhansky, *On a class of anharmonic oscillators*) — records and topics match, but the specific "Remark 4.7"/"Theorem 3.5"/"\(\lambda_g\to\infty\)" attributions and the claimed explicit \(p(x)+q(\xi)\) formula are **not independently verified** (abstract only). arXiv:1711.05628, 1306.6866, 1303.1387, 2611.37508, 1601.05997 were not fetched: **not independently verified**. None of these is cited by the payload, so no manuscript-level citation risk arises.

**Frontier and precedent.** `reports/graph/frontier.yaml` confirms the head edge `A.beyond-first-order-algebra-all-orders` at rank 1 with state token `attempted-open`, and records that a package on the operator-side step "needs that finding". The scalar reduction the payload invokes is documented in `verify_349_r1.py` L14–17 ("the label index \(k\) of the recorded \(P_1/P_2\) is frozen at \(k=3\) and the same field is used in both slots, as in proposal 348 groups C2/C4") and I located that precedent: `verify_348_r1.py` L854 uses `sandq[l, 3]` with a single scalar plane wave `pw2`. But `payload_src_348_r2.tex` and 348's `proposal-r2.md`/`review-r2.md` contain **no** occurrence of "scalar reduction", and grep over `chapters/*.tex` **and** `reports/ledger.md` for `scalar reduction|label index|label-index` returns **zero hits**. This is the basis of MAJOR 1.

**Emergence.** No violation. \(D_v\), \(Q_{vv}\), \(T_1\), \(S_1\), \(S_2\) are built from the operator's own coefficients and \(P_0^{-1}\), the recorded \(1/L\) multiplier (appH L4216, L4467). The payload introduces no new object on any background metric, and spacetime and the metric remain emergent.

## Findings

**[MAJOR 1] Location:** `payload_src_349_r1.tex` line 6 (repeated at line 78). **Finding:** the declared class includes "the scalar reduction of the label index **used above**". No such record exists. Grep over `chapters/*.tex` and `reports/ledger.md` for `scalar reduction`, `label index`, `label-index` returns zero hits; the corpus records the **label-indexed** actions at appH L4199–4201, \((P_1\phi)_k=\sum_lw_l([y^l,[a^l,\phi_k]]_\star+[a^l,[y^l,\phi_k]]_\star)-2\mathrm i\sum_lw_l[(\theta_0^TF\theta_0)^{lk},\phi_l]_\star\), in which the \(c\)-term genuinely couples \(\phi_l\) to the label \(k\), so the index does not drop out for \(P_1\). The reduction actually performed (freeze the second label index at 3, one scalar field in both slots) is documented in `verify_349_r1.py` L14–17 and precedented in `verify_348_r1.py` L854, but it is recorded in **no** integrated text. **Reason:** this is a hidden assumption presented as a corpus record, and it is load-bearing — it scopes *every* statement in the paragraph (lines 4–7 and the closer at line 78). A reader checking "used above" against appH L4196–4206 will not find it. **Required action:** state the reduction as a hypothesis of this paragraph and describe what it is, rather than pointing at a record that does not exist. Wording is a researcher choice (see FLAGS). No new physics.

**[MAJOR 2] Location:** `payload_src_349_r1.tex` lines 74–75. **Finding:** "the ratio growth recorded above is a \(y\)-dependence diagnostic rather than an \(L^2\)-unboundedness diagnostic." Read literally this is false: unbounded ratio growth *does* entail unboundedness, and the paragraph's own S2 (lines 40–45) derives unboundedness from exactly such a bound, \(\|P_1\phi_t\|\ge t\|D_v\phi\|-\|P_1\phi\|\). The intended reading — that the **five measured points** at appH L4469–4472 (16.8 to 65.9) witness the \(y\)-dependence without witnessing unboundedness, since in the affine subclass the ratio is the constant 2.83 while \(P_1\) is still unbounded, and the rigorous unboundedness is supplied by the concentration step — is correct and is what 348 review-r2 L71(3) and L92 already established. But it is not what the sentence says, and as integrated it would sit two lines after appH L4472 "so \(P_1\) is unbounded on \(L^2\)" and flatly contradict it. **Reason:** the smallest accurate record of the result is the standard for this appendix; an ambiguity that a neighbouring sentence resolves the wrong way fails it. **Required action:** specify *which* ratio growth is meant and name both directions. One clause; no new physics.

**[MAJOR 3] Location:** `payload_src_349_r1.tex` line 55 and lines 57–58. **Finding:** "and \(T_1\) is unbounded on the zero-mode subspace" and "the ratio of \(\|P_1\phi_t\|\) to \(\|P_0\phi_t\|\) grows without bound: \(P_1\) admits no finite relative bound" are stated **without** the hypothesis \(D_v\phi\ne0\) (equivalently, \(D_v\not\equiv0\), i.e. the dressing is not affine for that \(v\)). The declared class at lines 4–7 ("a dressing \(a\) of degree at most two") **includes** the affine subclass, and there \(D_v\equiv0\) — the pack's own control says so at `verify_349_r1.py` L476–478 ("for the affine dressing \(D_v\) is IDENTICALLY zero … unboundedness of \(P_1\) in the affine subclass must come from elsewhere") — and \(T_1=\pi_1(k)/L(k)\) is **bounded**: check G3 at L788–791 states verbatim "the affine \(T_1=P_0^{-1}P_1\) is the Fourier multiplier \(\pi_1(k)/L(k)\), scale invariant in \(k\) (residual 0), hence bounded on the unit sphere by \(S_1/\lambda_{\min}(K_w)\) and **bounded on \(S_0\)**". Payload line 71 says the same. Independently: in the affine subclass both \(k^TM_1k\) and \(L(k)\) are homogeneous of degree 2, so \(|k^TM_1k|/L(k)\) is bounded and \(P_1\) *is* \(P_0\)-bounded there — so line 58's "no finite relative bound" is also false over the declared class. **Reason:** the payload carries the qualifier correctly at line 44 ("whenever \(D_v\phi\ne0\)") and at lines 65–66 ("whenever \(Q_{vv}\phi\ne0\)"), so the omission at 55/57–58 is an internal inconsistency in hypothesis-carrying at the headline step of S3 — precisely the "exact hypothesis class stated versus class actually proved" check the dispatch asked for. **Required action:** carry the hypothesis at both locations, and note the affine subclass as the case where it fails. Two clauses; no new physics.

**[MINOR 1] Location:** line 7, "Four statements are new." **Finding:** overclaims novelty on two of the four. The \(\deg a\le2\) commutator truncation is already recorded at appH L2290 ("In the same calculus \(\mathrm{ad}^X_\mu f=\sigma^\mu\star f-f\star\sigma^\mu\) is \(\mathrm i\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu\partial_\beta f\) exactly for \(\sigma^\mu\) of degree at most 2") and at L4290; the cubic-degree boundary at L4460–4462; and statement 3's composition-symbol premise at L4466–4468 — which the proposal's own correction 3 disclaims. **Reason:** the genuinely new content is the translation identities (Lemmas A, B, D) and their consequences, not the truncation or the composition symbol. **Required action:** either drop "new" or name what is new relative to what is recorded. Wording is a researcher choice.

**[MINOR 2] Location:** lines 21–23, "\(P_1\) and \(P_2\) are **exactly** second-order differential operators whose coefficients are affine in \(y\), and at most quadratic in \(y\), respectively." **Finding:** "exactly second-order" is ambiguous between "the order is exactly 2" and "no order higher than 2 appears", and on the first reading it is stronger than the corpus's own record. The degrees are verified (pack B1: \(\deg q_1=1\) on 16/16, \(\deg r_1=0\), \(s_1=0\); B2: \(\deg q_2\le2\), \(\deg r_2\le1\), \(s_2=0\)), but the *order* being exactly 2 can degenerate on the two families 348 review-r2 L67 recorded (a quadratic dressing whose components all depend on one chart coordinate; the 20-dimensional space of genuinely non-affine dressings with identically vanishing sandwich). Note the precedent cuts here: 348's review accepted the analogous descriptor **only because** that payload carried explicit family scoping ("non-constant on the checked family", "On a quadratic witness"); 349's class declaration at lines 4–7 carries none. **Required action:** disambiguate ("second-order, with no higher order appearing") and/or carry the scoping 348 carried.

**[MINOR 3] Location:** line 63, \(D_v^{(2)}\). **Finding:** used without definition. The payload defines \(D_v\) at lines 28–31 but never \(D_v^{(2)}\); the definition exists only in `verify_349_r1.py` L687 (\(\sum_{bn}(\partial_v^2q^{(2)}_{bn})\partial_b\partial_n\)). A reader cannot tell whether it is the analogous operator built from \(P_2\)'s coefficients. **Required action:** one clause. Note the pack verifies its coefficients are degree [1] (affine, not constant), which is consistent with \(P_2\)'s coefficients being at most quadratic but is not stated in the payload.

**[MINOR 4] Location:** lines 84–86. **Finding:** "The relative-bound statement rules out one route to the resolvent series and establishes no other" is adequate, but the payload never records that failure of a *sufficient* criterion is not a divergence statement, while the corpus does at appH L4441–4446 ("The criterion is sufficient, not necessary", with \(t=0.7\), \(\epsilon=1\) giving 1.89 ≥ 1 and the series still converging since \(r^*=1/0.7>1\)). A reader could take line 66's "the operator-norm Neumann criterion fails for every \(\epsilon\ne0\)" as implying divergence. **Required action:** none strictly (lines 84–86 cover it); optional one-clause cross-reference to the sufficient-not-necessary record.

**[MINOR 5] Location:** lines 51–55. **Finding:** the payload does not record that \(T_1\) maps \(S_0\) into \(L^2\), so Lemmas B and D read as formal identities. I proved the missing step myself (check 10 above): for \(\phi\in S_0\), \(\int P_1\phi\,dy=\int D_v\phi\,dy=0\), so \(1/L\cdot\) of both is square-integrable near \(k=0\) in four dimensions. **Required action:** one clause, or an explicit reliance on the corpus's own \(S_0\) setting at appH L4436–4437.

**[MINOR 6] Location:** pack `verify_349_r1.py` group G. **Finding:** there is no affine-subclass control for \(Q_{vv}\), so S3's fourth statement ("whenever \(Q_{vv}\phi\ne0\) the criterion fails for every \(\epsilon\ne0\)") and S4's ("the criterion … is available") are joined on the affine subclass only by the corpus's exact affine analysis, not by 349's own Lemma D. I closed this analytically myself (check 11): \(Q_{vv}\equiv0\) identically for affine dressings, so there is no conflict. **Required action:** optional — one control, or one clause noting that \(P_2\) is constant-coefficient on the affine subclass.

**[MINOR 7] Location:** lines 86–88, "This paragraph leaves Problem~A OPEN…". **Finding:** the closer's *repetition* is the convention and is **not** a defect — appH already uses the per-paragraph closer seven times (L3779, L3840, L3883, L3924, L4149, L4363, L4489), and 348 review-r2 L71(4) ruled it "the convention, not a repeated-line defect". The residual point is only the generic "This paragraph": every existing instance names the paragraph type ("This beyond-first-order data paragraph", "The slice-generators paragraph", "This state-clause paragraph"). **Required action:** name it, e.g. "This operator-side paragraph".

**[MINOR 8] Location:** `proposal-r1.md` status sections (L93–94, L131–132, L668–669, L937–938). **Finding:** the proposal records the status correctly and consistently and quotes the proposed closer, but does not reproduce the appH L15–24 "Ledger label" paragraph verbatim, which 348 review-r2 L20–31 did and which is the form in which the status is checked against the ledger. **Required action:** none (documentation only).

**[MINOR 9] Location:** `proposal-r1.md` decision D6. **Finding:** the tolerance justification is internally muddled. D6 says a 1e-9 threshold "would have failed a true identity (the round-1 value was 7.55e-06 at the then-larger t range)" and rejects "keeping 1e-9 and excluding t=4"; but E5 excludes t=5, 6 and the t=4 residual is 2.51e-11, so 1e-9 would pass on the retained grid. The 1e-8 is a conservative leftover from the larger range. **Required action:** none (proposal-side documentation; no manuscript effect).

**[MINOR 10] Location:** provenance of the r1b revision. **Finding:** the vacuous-F5 intermediate version was never pinned in a `.v1.bak`; `payload_src_349_r1.tex.v1.bak` vs `.tex` differs at exactly lines 65–66 (the \(Q_{vv}\phi\ne0\) qualifier) and `verify_349_r1.py.v1.bak` vs `.tex` adds `_isbool`, the two assertions and F5 in its fixed form. So the auditable trail jumps from the pre-F5 version straight to the fixed version. **Required action:** none; recorded so the author knows the vacuous intermediate exists only in the proposal's narrative.

**No blocking findings.** No finding shows a central step false, unsupported or circular: Lemmas A, B and D are exact identities I re-derived to residual 0, the unboundedness and no-relative-bound conclusions follow from them by the triangle inequality alone, and the affine separation (S4) is correct.

## Scope of what is established

**Proved (established derivation, exact, no inequality beyond the triangle inequality), within the class named at payload lines 4–7:**

- **S1** the Moyal commutator truncation for \(\deg a\le2\), and the failure at cubic degree where the \(n=3\) term survives. The truncation itself is **not new** (appH L2290, L4290); the exactness checks are.
- **S2** Lemma A, \(P_1\phi_t=(P_1\phi+t\,D_v\phi)_t\), exact; the falsity of the unshifted form whenever \(D_v\phi\) is non-constant; and \(P_1\) unbounded on \(L^2\) at a rate linear in \(t\) **whenever \(D_v\phi\ne0\)**. This is the concentration step 348 proposal-r2 L767–778 identified as missing and 348 review-r2 L71(3) named as "the standard concentration argument". **DERIVED.**
- **S3** Lemma B, \(T_1\phi_t=(T_1\phi+t\,P_0^{-1}D_v\phi)_t\), exact; Lemma D, \(P_2\phi_t=(P_2\phi+t\,D_v^{(2)}\phi+\tfrac{t^2}{2}Q_{vv}\phi)_t\) with \(Q_{vv}\) constant-coefficient, exact. **DERIVED.**
- **S4** the affine separation: \(P_1\) unbounded via the degree-two homogeneous multiplier \(k^TM_1k\) while \(T_1=\pi_1/L\) is bounded and \(\epsilon S_1+\epsilon^2S_2<\lambda_{\min}(K_w)\) is available. **DERIVED** (and I confirmed \(Q_{vv}\equiv0\) there, so S3 and S4 do not conflict).

**Bounded negative — the exact hypothesis class, stated explicitly.** The no-go holds for: the constant-\(\theta_0\) Darboux class; Euclidean section; weights \(w>0\); \(\xi=1\); a dressing \(a\) of degree at most two in the chart coordinate \(y\); the reduction of the label-indexed operators to a single scalar field with the label index frozen at a fixed value (**an additional hypothesis beyond appH L4196–4206, not a corpus record** — MAJOR 1); symbols in \(S_0\), Schwartz with \(\hat\phi(0)=0\); the unweighted \(L^2(\mathbb R^4,dy)\) with its translation-invariant norm; the decomposition \(P_X=P_0+\epsilon P_1+\epsilon^2P_2\) with \(P_0=\sum_lw_l\,\mathrm{ad}^2_{y^l}\) as free part; and — the hypothesis the payload omits and MAJOR 3 restores — \(D_v\not\equiv0\) for the chosen \(v\), i.e. the dressing outside the affine subclass. Within that class: \(P_1\) admits no finite relative bound with respect to \(P_0\), the analytic-perturbation relative-boundedness hypothesis is unavailable **for this decomposition**, and the operator-norm Neumann criterion fails for every \(\epsilon\ne0\) whenever \(Q_{vv}\phi\ne0\). **This does not close anything** (hard rule 3): it is a bounded no-go about one decomposition in one norm, and the payload's own lines 84–86 say it "rules out one route … and establishes no other".

**Conditional:** every statement beyond the affine subclass; the availability of \(\epsilon S_1+\epsilon^2S_2<\lambda_{\min}(K_w)\) is conditional on the affine subclass and rests on the corpus at appH L4428–4440, not on 349.

**Not derived / open:** the resolvent series convergence beyond the affine subclass; the identification sub-problem; the Presentation-A algebra as an operator algebra; the reduced state and modular Hamiltonian of Definition~\ref{def:rhoD}; extension of the centre beyond first order; any Lorentzian section; and **Assumption~\ref{ass:dictionary}, derived nowhere**.

**Status:** Problem A remains **OPEN, CRITICAL PATH for the matrix-derived label, completion PROGRAMME CONDITIONAL**. The payload's statements are DERIVED identities within the stated class; Problem A's completion classification is unaffected and unchanged. No label, priority or completion classification is proposed (proposal L937–938: "None").

**Relaxations that could still favour the infrared / full-GR derivation, ranked** (per the 2026-10-15 author directive; I name the hypothesis each relaxes without developing any of them as research):

1. **Bounded-geometry / weighted-norm symbol class** — appH L4473–4475 already names and leaves open "a bounded-geometry hypothesis, symbols with bounded derivatives in weighted norms". This relaxes exactly the hypothesis Lemma C consumes: unbounded \(y\)-growth of \(P_1\)'s coefficients under a translation-invariant \(L^2\) norm, where \(\phi_t\) escapes to infinity. **Most promising**: it is the manuscript's own named relaxation, it attacks the load-bearing hypothesis directly, and the frontier records that a package on the operator-side step needs it.
2. **Change the norm rather than the symbol class** — modulation-space / phase-space (FBI-type) norms, or weights \((1+|y|)^{-s}\), in which translation does not preserve the norm and the \(t\)-linear growth of Lemma A is absorbed. Distinct from 1: it relaxes the space, not the coefficients.
3. **A different free part, or no Neumann series at all** — Lemma C is a statement about the decomposition \(P_X=P_0+\epsilon P_1+\epsilon^2P_2\) with \(P_0\) as free part, and the payload scopes it "for this decomposition". Treating the full \(P_X\) as the free operator, or using a parametrix/resolvent construction instead of a Neumann series, sidesteps the relative-bound hypothesis entirely. Note the corpus's own Kato uses (appH L6341, L6438, L6478, L11109) take the relative bound as an explicit **supposition** about a different, Dirac-type pair, so this is not a contradiction of anything merged; but it was a scout lead ("Untested; requires a relative-bound estimate NAMCG has not stated"), never a manuscript route.
4. **A weaker topology** — the corpus's sharp root criterion \(r^*\) is pointwise on \(|\nu|=1\); convergence sector-wise, or in the strong operator topology, is not killed by \(\|\epsilon T_1+\epsilon^2T_2\|=\infty\).
5. **Further restriction of the dressing class** — reducing to dressings with \(\partial_vq_{bn}=0\) lands back in the affine subclass, which is already done and is PROGRAMME-CONDITIONAL. **Least promising**: it is a further scope reduction, and hard rule 3 forbids treating it as closure.
6. **Route (a), independent of the no-go** — deriving Assumption~\ref{ass:dictionary} from the matrix model (ch17 L400–409, L408–409). Not a relaxation of the no-go but the other branch of the Problem A item, and the one ch17 L688–693 makes upstream of B and F.

Within-core routes could relax, without my originating them: the norm (2), the decomposition/free part (3), the topology (4), or the coefficient class (1).

## Recommended disposition

**Revise, then integrate.** The package is a coherent, consequential sub-lemma package: it supplies the one step 348 explicitly identified as missing (proposal-r2 L767–778: "the standard Gaussian-concentration step … which the pack does **not** prove symbolically"; "If you want the inference made explicit in the text, that is a **new** round-3 edit … I would need your finding to justify enlarging the diff"), and it relocates the obstruction honestly. The claims genuinely share one context — one class, one set of translation identities, one witness, one anchor — so no separation or consolidation is requested. Bundle size is appropriate and the significance is real: an important sub-lemma plus a bounded negative that constrains a critical-path target.

Integrate only after the three MAJOR findings are fixed. All three are wording-level and need no new physics, so this should be a short round 2. Do not integrate as-is: lines 55 and 57–58 would put a statement in the manuscript that the package's own check G3 contradicts, and lines 74–75 would contradict appH L4472.

No `LABEL-CHANGE-PROPOSED` (the closer restates the ledger verbatim; proposal L937–938 records "None"), no `AUTHOR-DECISION`, no `PRIOR-CLAIM-ERROR` (no merged claim is wrong — appH L4472–4473 is true and now independently supported, and 348 review-r2 had already demoted the ratios), no `SME-CONSULT` (nothing in the verdict turns on a literature question; the payload cites nothing, and the two records I fetched match on record and topic), no `BREAKTHROUGH`.

**On BREAKTHROUGH, the borderline reasoning stated explicitly.** The frontier calls the operator-side link "THE MISSING STEP", and 349 does derive one side of it exactly. I nonetheless do not flag it, for three reasons: (i) the 2026-10-15 directive excludes bounded no-go results, and S3's headline is a bounded no-go inside one decomposition in one norm; (ii) Lemma A is a sub-lemma closing a gap inside an already-integrated bounded positive (348, ordinal 245), not a derivation of a critical-path step — the resolvent series beyond the affine subclass is still not derived and `ass:dictionary` is derived nowhere; (iii) MILESTONE trigger 1 requires deriving an important *remaining* step for a Chapter 17 problem, and the state clause's convergence remains open. The author should nonetheless see that the operator-side link is now closed on one side, since that materially changes what route (b) sub-problem 1 can achieve.

**Milestone triggers, against `MILESTONE.md` as written.** M1 no — no important remaining step derived (Problem A stays OPEN; the state clause beyond the affine subclass is open; `ass:dictionary` derived nowhere). M2 no — S3 does not rule out a class of routes the manuscript keeps open: appH L4473–4475's bounded-geometry relaxation is explicitly left open by the payload's own lines 84–86, the operator-norm Neumann criterion was already recorded as unavailable at L4472–4473, and the Kato route was a scout lead, not a manuscript route. M3 no — no merged or accepted claim is shown wrong; both conclusions at appH L4472–4473 survive. M4 no — no status, priority or completion-classification change proposed. M5 no — additive; no structural change to the core, no scope change making a critical-path dependency optional; spacetime remains emergent. No stop condition fires from this review.

## Corrected snippet

All three corrections need **no new physics and no new assumption**. One extra assumption is made explicit rather than added: the scalar reduction itself (freezing the label index at a fixed value and using one scalar field in both slots) is a hypothesis **beyond** what appH L4196–4206 records; correction 1 makes that visible instead of pointing at a corpus record that does not exist.

**MAJOR 1 — lines 5–7 and line 78.** Replace

```
\(w\) and \(\xi=1\), a dressing \(a\) of degree at most two in the chart
coordinate \(y\), the scalar reduction of the label index used above, and
symbols whose Fourier transform vanishes at the origin. Four statements are new.
```

with

```
\(w\) and \(\xi=1\), a dressing \(a\) of degree at most two in the chart
coordinate \(y\), the reduction of the label-indexed operators recorded above
to a single scalar field, with that index frozen at a fixed value, and
symbols whose Fourier transform vanishes at the origin.
```

and at line 78, `on the scalar reduction of the label index` → `on that scalar reduction`. The final sentence of line 7 ("Four statements are new.") is deleted, which also discharges MINOR 1; if the novelty record is wanted, it belongs in the ledger rather than in the payload, since the truncation and the composition symbol are recorded at appH L2290, L4290 and L4466–4468.

**MAJOR 3 — lines 55 and 56–58.** Replace

```
and \(T_1\) is unbounded on the zero-mode subspace. Moreover
\(P_0\phi_t=(P_0\phi)_t\) freezes the denominator, so the ratio of
\(\|P_1\phi_t\|\) to \(\|P_0\phi_t\|\) grows without bound: \(P_1\) admits no
finite relative bound, and the relative-boundedness hypothesis on which
```

with

```
and \(T_1\) is unbounded on the zero-mode subspace whenever \(D_v\phi\ne0\);
on the affine subclass \(D_v\) vanishes identically and \(T_1\) is bounded, as
the fourth statement records. Moreover \(P_0\phi_t=(P_0\phi)_t\) freezes the
denominator, so the ratio of \(\|P_1\phi_t\|\) to \(\|P_0\phi_t\|\) grows
without bound whenever \(D_v\phi\ne0\): \(P_1\) admits no finite relative
bound, and the relative-boundedness hypothesis on which
```

**MAJOR 2 — lines 73–75.** Replace

```
of the operator-norm Neumann criterion, and the ratio growth recorded above is
a \(y\)-dependence diagnostic rather than an \(L^2\)-unboundedness diagnostic.
```

with

```
of the operator-norm Neumann criterion, and the five measured ratios recorded
above witness the \(y\)-dependence without witnessing unboundedness: on the
affine subclass the ratio is constant while \(P_1\) is unbounded, and the
unboundedness itself is supplied by the concentration step above.
```

**MINOR 3 — line 63**, optional one-clause addition after `with \(Q_{vv}\) constant-coefficient`: insert `where \(D_v^{(2)}\) is the analogous constant-derivative operator built from the coefficients of \(P_2\),`.

**MINOR 5 — after line 54**, optional: insert `Both \(P_1\phi\) and \(D_v\phi\) have vanishing integral on \(S_0\), so \(1/L\) applied to either is square integrable and the identity holds in \(L^2\).`

**MINOR 7 — line 86**, `This paragraph` → `This operator-side paragraph`, matching the seven existing closers.

Relevant paths: `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/349-operator-side-link-state-clause/payload_src_349_r1.tex`, `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/349-operator-side-link-state-clause/verify_349_r1.py`, `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/349-operator-side-link-state-clause/proposal-r1.md`, `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/appH-microscopic-proofs.tex`, `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/ch17-agenda.tex`, `C:/Users/redgi/Projects/namcg-lab@gpu/reports/ledger.md`, `C:/Users/redgi/Projects/namcg-lab@gpu/reports/graph/frontier.yaml`, `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/348-a-state-clause-resolvent-convergence/review-r2.md`, `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/348-a-state-clause-resolvent-convergence/verify_348_r1.py`, `C:/Users/redgi/Projects/namcg-lab@gpu/MILESTONE.md`. I wrote nothing; the only artefacts created were the generator's `appH-spliced-349-r1.tex` inside the proposal folder and the cert's scratch trees, which the cert reports removing.
