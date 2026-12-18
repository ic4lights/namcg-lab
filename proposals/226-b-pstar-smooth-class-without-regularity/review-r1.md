The live `chapters/appH-microscopic-proofs.tex` remains at the PRE pin `d39752ea...` — my review modified nothing in the manuscript (the `M` status is the author's pre-existing uncommitted state). Here is my review.

---

VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
The package's central mathematics is valid and independently re-derived: the angular cohomology residue is a genuine bounded no-go for the unqualified smooth-class direct sum, the metric classification and the replacement hypothesis (*) are correct, and the insert-only conditional payload is byte-verified, cert-clean and scope-bounded. The only findings are MINOR record/wording items that do not block.

## Source reading
Digest + targeted reads (no full scan claimed). The tree is permanently dirty, so `make_digest --check` was not relied on (recorded memory); every anchor-critical pin was re-hashed live against bytes. Read in full: the complete proposal package (`proposal-r1.md`, `payload_src_r1.tex`, `splice226_r1.py`, `cert226_r1.py`, `verify_direct_sum.py`, `explore_axis_singular.py`, `JOURNAL.md`, `probe-diag2.txt`); `chapters/appH-microscopic-proofs.tex` L2196-2240 (Problem-B ledger label + Missing step) and L2688-2822 (the chain-3 record: items 221-224 paragraphs, regularity clause L2768, teeth L2757, anchor L2773); `chapters/ch17-agenda.tex` L116-140 (Problem B criterion) and L663-686 (`ass:dictionary` gating L671-676); `reports/ledger.md` ## 220-225; `MILESTONE.md`; `reports/graph/frontier.yaml` (edge existence). All 14 supplied pins MATCH. No file was unreadable.

## Claim under review
Problem B (reduced-density-matrix stationarity / the linear P\_* system), chain-3 edge `B.nonblock-h2-pstar-smooth-class-without-regularity-hypothesis`. `Status: OPEN. Priority: CRITICAL PATH.` (appH L2203, verified live). Two-outcome package: (1) bounded no-go — the angular profile `(p_0/r^2,0,0,0)=p_0 dθ` solves all P\_* residuals on the chart minus the axis yet lies outside `span{r}(+)G`, so the unqualified smooth-class direct sum is false; (2) replacement — the strictly weaker hypothesis (*) "`r^2A` extends continuously to the axis with value 0" recovers `null(P_*)=span{r}(+)G`. Original target: prove the direct sum without regularity, **or** derive a replacement, **or** record a bounded no-go. The package delivers the replacement + no-go + classification (the edge was marked closable "as a scoped derivation package").

## Checks performed
- **Pins:** all 14 SHA-1/size pins verified live; appH no BOM, 0 bare LF, 6,769 CRLF, status count 21; full anchor paragraph line unique (L2773); Problem-B status quote present.
- **Reproduction pack re-runs (all reproduced):** `verify_direct_sum.py` 25 PASS + ALL PASS; `explore_axis_singular.py` 23 PASS + ALL PASS; `splice226_r1.py` guards CLEAN, all kit + manual controls FIRE, PRE/INS/POST/status/accounting match, regenerated artifact byte-identical to the pinned `appH-spliced-r1.tex`; `cert226_r1.py` re-run FRESH out-of-repo: `rc=[0,0,0,0]`, 0 undefined/multiply-defined, 0 Overfull >2pt (max 0.000), 575 pp, 10 NEW probes present, 4 present-controls present, 9 absent-probes absent, injection teeth True, git-diff control FIRED, `CERT226R1 PASS`.
- **Independent re-derivation** (my own `scratch/gk226/gk_rederive.py`, fresh construction from appH L2691-2699, not the researcher's `buildA`): dθ closed + loop integral 2π; closed profile ⇒ δΘ=0 ⇒ dG=N=δρ=0 (angular class is a full-system solution); the four metric identities met02/met03/met12/met13 for A=p/S (all exact); the chain step ∂_S(δρ)=2θ_1∂_S²(SA) under the C-conditions (no regularity); the teeth parity obstruction (dG[0,3] odd part −θ_1²θ_2x²/S≠0) and teeth ∂_3A=1/S≠0 (not on the reduced set). All CONFIRMED.
- **Reverse reconstruction:** POST minus INS == live PRE byte-for-byte (`d39752ea`/1,350,461) — insert-only proven.
- **Teeth reconciliation:** ledger ##223 / appH L2757 (coupling-scoped), item-224 E4 (metric residuals automatic *on the reduced set*), and item-226 (teeth not full-system solutions) are mutually consistent — the teeth are not on the reduced set, so no record overstates.
- **Ligature fix:** the correction was to the PROBE (NEW list uses "weaker than regularity at"), not the payload (payload line 5 retains "strictly"); `probe-diag2.txt` documents the pdftotext "st"→"s√" artifact; corrected probes are ligature-free and present.
- **Payload conventions:** 1 status sentence (21→22), title "(conditional; not closure)", ASCII-only, no new `\label`/`\cite`, CRLF additive 6,769→6,778, 0 bare LF, no BOM, INS accounting closed.

## Findings
- **F1 — MINOR (record-only).** `proposal-r1.md` L227/L240 expected output says "22 `CTRL-* FIRED` (kit)"; the kit actually emits **23** under this GuardConfig (22 base + the first-token control; cite control skipped). Identical off-by-one to the item-223 precedent (28→29, ruled MINOR record-only). PRE/INS/POST/status/accounting all match. *Action:* correct the proposal record; does not block.
- **F2 — MINOR (record-only).** `proposal-r1.md` L226 describes `verify_direct_sum.py` as "18 predicates + 7 fault-injection controls"; the actual split is **16 predicates + 9 controls** (total 25, ALL PASS, correct). *Action:* correct the proposal record; does not block.
- **F3 — MINOR (coherence, adjudicated OK).** appH L2757 "The regularity hypothesis is essential" vs the payload's "can be replaced by the weaker hypothesis (*)". **Adjudication: insert-only is correct.** L2757 stays true under its coupling-scoped reading (the teeth do violate ∂_3A=0 at the coupling level, appH L2755-2757), and the new payload records the refinement adjacently. I read "essential" as "some axis condition is essential", not "regularity specifically is unweakenable". No clause edit required; the author may optionally clarify at diff-review.
- **F4 — MINOR (wording).** The payload's "four of the metric residuals" uses verification-framework terminology; `chapters/` records only "two metric conditions" (L2733/L2764, quoted verbatim in payload line 2). The mathematics is correct either way (both the four residual identities and the two L2703-2704 metric conditions force ∂_3p=∂_4p=0; I verified both). Not a required revision; surfaced for the author's diff-review.

No blocking or major findings.

## Scope of what is established
- **(1) No-go — DERIVED (bounded).** On the chart minus the axis, within the rotation-invariant ansatz and θ_1θ_2≠0, the angular profile is a full-system solution outside `span{r}(+)G`; the unqualified smooth-class direct sum is FALSE. This rules out only the *unqualified* statement, which the manuscript always presented as conditional on regularity (L2768); it does not close or re-scope B.
- **(2) Classification — DERIVED, scoped to the A-channel family** (C=B_3=B_4=0): metric conditions force p=const; the only 1/r²-pole full-system solutions in that family are the angular class. A full no-regularity classification of the B/C channel is **not** claimed (recorded open).
- **(3) Teeth sharpening — DERIVED.** The teeth are not full-system solutions; the item-223 teeth clause (coupling-scoped) stays true.
- **(4) Replacement (*) — PROGRAMME-CONDITIONAL.** (*) is a *hypothesis*, not derived; the direct sum under (*) is conditional. (*) is strictly weaker than regularity (witness A=x³/√S). Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; the Missing step (δS_D=0) is untouched; input (I) stays a hypothesis; the item-225 fork is untouched; LINEAR framing permanent.
- **Still OPEN:** Problem B. The unqualified direct sum is proved false (not an open step); any closure must be conditional on (*)/regularity or re-scope the target.

**Open avenues after this bounded no-go (ranked, per the author directive):** (1) derive (*) or an equivalent axis condition from the programme's own structure (matrix-integral measure / OS selection of P\_*) — gated on input (I)/the item-225 fork; (2) a full no-regularity classification of the B/C channel (C,B_3,B_4); (3) the Problem-B Missing step δS_D=0 itself (the actual completion gate, upstream-gated on Problem A for DERIVED status). None is originated here.

## Recommended disposition
**Integrate as-is** (insert-only). The integrator uses THESE pins and re-verifies the PRE pin against the live tree at integration time (another chain may have moved the anchor); the integrator owns the build.
- **PRE (live appH at review time):** sha1 `d39752ea2e28b887f800e1f73129dc4c80562bcf`, 1,350,461 B, 6,769 CRLF, status count 21.
- **INS:** sha1 `a547e7423527f5392165cc7d047aaace5a9c929b`, 3,422 B, 9 CRLF lines, ends `...PROGRAMME CONDITIONAL.\r\n\r\n`.
- **POST (artifact `appH-spliced-r1.tex`):** sha1 `969868f3808857c3351b1ffa0e6d761311bc0b44`, 1,353,883 B, 6,778 CRLF, status count 22.
- **Accounting:** 1,353,883 = 1,350,461 + 3,422; status 21→22; CRLF 6,769→6,778; 0 bare LF; no BOM.
- **Anchor:** the unique Order-\(\LUV^2\) paragraph line containing "locality of the coupling on the replica cover" (PRE L2773 → POST L2782); payload inserted immediately before it, occupying POST L2773-2781.
- **Build expectations:** 575 pages, 0 undefined/multiply-defined refs, 0 Overfull \hbox >2pt, `rc=[0,0,0,0]`.
- Reverse reconstruction (POST − INS == PRE byte-for-byte) was confirmed; the integrator should reproduce it.

Record corrections (F1, F2) are proposal-record only and do not affect the payload or integration.

## Corrected snippet
None required for the payload or manuscript (insert-only stands; no clause replaces this round). Optional, for the proposal record only — F1: change "22 `CTRL-* FIRED` (kit)" to "23"; F2: change "18 predicates + 7 fault-injection controls" to "16 predicates + 9 controls". No new physics or assumptions are introduced by either.

Working journal: `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk226\journal.md`; independent re-derivation script: `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk226\gk_rederive.py`.