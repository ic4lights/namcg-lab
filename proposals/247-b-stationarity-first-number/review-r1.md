VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR, RESEARCHER-DECISION | PROGRESS: first | OPEN: 1/1

## Verdict

The central correction — that the counted tensor-block family is constrained by the ordinary coordinate trace \(\delta G^\mu{}_\mu=0\), not by the fixed-volume condition \(\operatorname{Tr}(G^{-1}\delta G)=0\), and that the fixed-volume constant mode is \(c=-\theta_1^2\theta_2^{-2}C\) — is correct, and I re-derived it independently by two routes. Two wording/consistency revisions are required before integration, plus three minor pack/notation corrections.

## Source reading

**Digest + targeted reads.** Not a full scan. The 3(a) periodic full scan is not due at ordinal 162 (ledger `## 246`, 2026-12-21: "3(a) full scan NOT due at ordinal 161 ... next due ordinal 163"). Rule 3(c) is **not** triggered: the payload changes no definition, assumption, scope statement or status passage. No semantic full scan of `chapters/**/*.tex` was performed; what I did perform is a mechanical line scan of all 30 chapter files for the gapscan object strings and my own greps for the conflation's vocabulary, plus targeted reads of every passage relied on. `make_digest.py --check` printed `DIGEST CURRENT`, which is vacuous on this permanently-dirty tree, so I re-hashed all pins myself. All live pins match the dispatch and the generator's pins: appH `df10164ac15ceef5e7312fb83f1a888a0dc78a45` / 1,396,124 B; ch17 `76e2d8bfbb938631eae3295fa3caef30097e6e34` / 39,763 B; ledger `c7e412cdd9098d98f42d06fe1bd7555e515c86a4`; frontier `3e8a378855bc1304b9a6f75dd0405e284b824d8b`.

## Claim under review

Three claims, one package:

1. **Correction (headline).** appH L2283-2285 attaches "records the first-order \(\delta\rho=0\) directions as the variations at fixed \(G\)-volume density, on which \(\delta G\) is traceless" to the counted family displayed at L2279-2281, whose constraint is \(c=-a-\tfrac{t}{2}b\). That identification is false off the isotropic locus. The family's own constraint is the ordinary trace; the fixed-volume condition is a different linear condition, and the constant mode the manuscript records as "(the constant relative rescaling of the two blocks)" at L2293 is the ordinarily-traceless mode \((C,0,-C)\), not the \(\delta\rho=0\) mode \((C,0,-\theta_1^2\theta_2^{-2}C)\).
2. **Bounded no-go / gapscan.** No line of any `chapters/*.tex` contains both a matrix/fluctuation operator (`A_n`, `G_n`, `G_1`, `B`, `P`) and a chart deformation object (`\delta G`, `Θ`, `\varpi`, `\delta\omega`, `\delta\rho`), so no chart-to-matrix realization map is recorded in the appendix.
3. **PLAN-HAZARD records** (shape fork, the radial-family non-identification, the two-trace conflation) recorded without new mathematics.

Original target, quoted from the current agenda `chapters/ch17-agenda.tex` L664-665: "Problem~B: derive the fixed-volume tensor-block stationarity from the microscopic action, not only for conformal variations." Problem B in the problem-ledger appendix, verbatim (`chapters/appH-microscopic-proofs.tex` L2202-2205, label `sec:status-B`):

> Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived.

**Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.**

Discrepancy to report per CLAUDE.md rule 1: the current critical-path dependency order at `chapters/ch17-agenda.tex` L652-669 is **D1, C, F, N, B, G**, with L671-676 stating "Problems~A and~E are not placed in this sequence. Each removes a premise ... so either may be attacked at any point. A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is." This differs from the standing snapshot in my instructions (A, B, C, D1, E, F, G-derived, N). I reviewed against the current text.

## Checks performed

**Independent re-derivation of the central correction (direct verification).** Not taken from the researcher.

- Ordinary trace on the counted family: \(\delta G^1{}_1+\delta G^2{}_2 = (a+bx_1^2)+(a+bx_2^2)\), plus \(2c\) from the transverse block, giving \(\delta G^\mu{}_\mu = 2a+bt+2c\) with \(t=x_1^2+x_2^2\); this vanishes identically under \(c=-a-\tfrac{t}{2}b\) ✓.
- \(G\)-trace: \(G=\operatorname{diag}(\theta_1^{-2},\theta_1^{-2},\theta_2^{-2},\theta_2^{-2})\), so \(\operatorname{Tr}(G^{-1}\delta G)=\theta_1^2(2a+bt)+2\theta_2^2c\), exactly the payload's display ✓. Difference on the family \(=(\theta_1^2-\theta_2^2)(a+\tfrac{t}{2}b)\), vanishing for all \((a,b)\) iff \(\theta_1^2=\theta_2^2\) ✓ — the two conditions genuinely differ off isotropic.
- Second route through \(\Theta\): \(\omega=\Theta^{-1}\), \(\omega_{12}=-1/\theta_1\), so \(\delta\theta_1=\theta_1^2\delta\omega_{12}\) and \(\delta G_{11}=-2\delta\omega_{12}/\theta_1\), \(\delta G_{33}=-2\delta\omega_{34}/\theta_2\). \(\delta\rho=0\iff\theta_1\delta\omega_{12}+\theta_2\delta\omega_{34}=0\iff\theta_1^2\delta G_{11}+\theta_2^2\delta G_{33}=0\iff\operatorname{Tr}(G^{-1}\delta G)=0\) ✓. Constant mode ratio \(\delta g_1:\delta g_2=-\theta_2^2:\theta_1^2\Rightarrow(a,c)\propto(1,-\theta_1^2/\theta_2^2)\) ✓. The old \((C,0,-C)\) has \(G\)-trace \(2C(\theta_1^2-\theta_2^2)\neq0\) off isotropic ✓, i.e. it is the ordinarily-traceless mode. Two hand slips I made en route (an inverted ratio, and a wrong block assignment at the corroboration) were caught by recomputation; the payload is right on both.
- Corroboration at appH L3381 re-derived exactly: with \(G_\perp\) the block normal to \(\Sigma\) (the \((x^1,x^2)\) block, metric \(F^2\delta\)) and \(G_\parallel\) the \((x^3,x^4)\) block (metric \(\beta^2\delta\)), \(\delta G=2\phi(G_\perp-G_\parallel)\) gives \(\delta g_1=2\phi F^2\), \(\delta g_2=-2\phi\beta^2\); \(G\)-trace \(=(1/F^2)(4\phi F^2)+(1/\beta^2)(-4\phi\beta^2)=0\) ✓ and ordinary trace \(=4\phi(F^2-\beta^2)\) ✓, including the factor 4 and the sign. Consistent with L3388 "the normal block is rescaled by \(1+2\phi\)". This is a genuine \(\delta\rho=0\) direction that is *not* ordinarily traceless — direct evidence for the correction.
- Transversality \(2(a+tb)'+b=0\) is \(\theta\)-independent ✓; both closures leave one free function plus one constant mode ✓.

**Prior-claim verification (PRIOR-CLAIM-ERROR).** The erroneous wording is integrated, not proposed: `chapters/appH-microscopic-proofs.tex` L2283-2285 and L2293, integrated at global ordinal 161 (ledger `## 246`, L8622 "INTEGRATED", POST pin `df10164a...` / 1,396,124 B). The wording was *mandated* by a prior gatekeeper finding — `proposals/246-b-tensor-block-stationarity/review-r1.md` finding F-G (L51) prescribed the current L2283-2285 phrasing and explicitly endorsed the "fixed-volume, transverse, rotation-invariant" label; finding F-A mandated the \(+C\) constant mode. Ledger `## 246` L8577-8578 independently records "(a,b,c) = (C,0,-C), the 'constant relative rescaling of the two blocks' of appH L3090". Item 247 reverses part of F-G and corrects F-A's mode. Both reversals are correct. This is a verified error in merged text, i.e. MILESTONE trigger 3.

**Reproduction pack (re-run by me, in the proposal folder).**

- `python -I scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`, exit 0 ✓.
- `python -I gapscan247.py` → `A_n` 3 (L3025, L3042, L6416), `G_n` 1 (L3042), `G_1=A_1^{-1}` 2 (L2263, L3027), "block quadratic form" 1 (L3025), conical-contact 5, `G_1BG_1P` 3 (L2256, L3027, L3029), `\Theta^{12}` 23, `\Theta^{34}` 18, `\delta G_` 5, `g^{(0)}` 59; intersection 0; bridge lines 3 (L3053, L3097, L3424); `invariants: ALL HOLD`, exit 0 ✓. Matches the recorded output.
- `python -I verify247.py` → `checks: 34  positive controls: 14  failures: 0`, exit 0 ✓. `python -I verify247b.py` → `checks: 17  positive controls: 5  failures: 0`, exit 0 ✓. Teeth cases run at \((\theta_1,\theta_2)=(1,2)\), genuinely off-default; C11e's `must_fail` is the isotropic-only constant mode, C10b's is "ordinary trace is not identically constant", C8 is scoped "Conditional lemma (hypothesis NOT supplied by the manuscript)" with C8c teeth and a sign-flip control.
- Payload guards re-run in memory: `CLEAN`; `positive controls: 22`, `DEAD: none` — no dead control.
- Out-of-repo compile certificate re-run: `python -I scripts/payload_kit.py cert C:/Users/redgi/AppData/Local/Temp/... chapters/appH-microscopic-proofs.tex=proposals/247-b-stationarity-first-number/appH-spliced-r1.tex --probe "ordinary coordinate trace" --probe "constant relative rescaling"` → `CERT PASS`, exit 0, every line matching the recorded certificate: rc=[0,0,0,0], 0 undefined citations, 0 undefined references, 0 multiply-defined, bibtex `Warning--` 0, Overfull hbox total 0 / >2.0pt 0 / max 0.000pt, 589 pages / 4,179,780 bytes, probes 1 and 9, `git diff --check` rc=0 with the trailing-space control FIRED rc=2, scratch trees removed.

**Splice accounting (my own code, not `payload_kit`).** PRE pin `df10164a...` / 1,396,124 ✓; anchor occurs exactly once ✓; R1_OLD and R2_OLD each occur exactly once ✓; my own CRLF normalization of `payload_r1.tex` (3,775 B on disk, no trailing terminator) gives 3,779 B ending CRLF CRLF, sha1 `5715701335236295be213b2f8ea0591b44775972`, 57 CRLF ✓ matching the recorded INS line; R1 → 1,396,144 (+20) ✓; R2 → 1,396,246 (+102) ✓; my independently recomputed POST is `b3da3240d50fd40fc838d7b28456ec4c7b500d70` / 1,400,025 B and **byte-identical** to `appH-spliced-r1.tex` ✓. Backslash survival: 75,370 (PRE) → 75,382 (post-correction) + 150 (payload) = 75,532 (POST) ✓. Anchor at PRE line 2312 → 2314 after corrections ✓ as the proposal states; payload occupies POST lines 2371-2427. Spliced file: 7,297 CRLF, 0 bare LF, 0 bare CR, no BOM, valid UTF-8 ✓.

**LaTeX and consistency.** New paragraph title occurs exactly once; no duplicate labels introduced (the 3 pre-existing duplicates are "Ledger label.", "Missing step.", "Status."). The payload segment contains no `\label`, no `\ref`, no `\cite`, so no `citecheck.py` run is required and there is no duplicate-label or undefined-reference risk. `bib/` untouched. No process language. The closing status sentence "Problem~B remains open and PROGRAMME CONDITIONAL." matches the ledger label verbatim. No status, priority or completion label is touched anywhere in the package ✓.

**Conflation sweep (targeted, mechanical).** Greps across all 30 chapter files for `traceless`, `trace-free`, `fixed-volume`, `constant relative rescaling`, `\delta\rho=0`: every other hit is a different context. `chapters/ch17-agenda.tex` L130-135 and L704-710 use "fixed-volume variations" correctly and do not assert that the counted family is fixed-volume. No further instance of the conflation found in what I read. I did **not** perform the semantic full scan that would certify this exhaustively.

**Literature.** No new or changed BibTeX entries; nothing cited by the payload. No citation to check.

## Findings

**F1. MAJOR — residual internal inconsistency left by Edit 2.** Location: `chapters/appH-microscopic-proofs.tex` L2290-2293 (as edited; the sentence Edit 2 modifies the constant mode in, but does not re-anchor its subject). Reason: after Edit 1, the display at L2281 states \(c=-a-\tfrac{t}{2}b\) for the family whose constraint is the ordinary trace. Edit 2 then puts \(c=-\theta_1^2\theta_2^{-2}C\) into a sentence whose grammatical subject is still "the fixed-volume, transverse, rotation-invariant tensor-block deformation space" derived from that family. The two values contradict — at \((a,b)=(C,0)\) the display gives \(c=-C\), the edited sentence gives \(c=-\theta_1^2\theta_2^{-2}C\), equal only on the isotropic locus. The resolving paragraph is inserted only after the bounded no-go paragraph, about 19 lines later, because the payload's own text says "the bounded no-go recorded above". So the integrated paragraph would contain a profile value that violates the constraint displayed nine lines above, with the conflict signposted only implicitly by "on the isotropic locus \(\theta_1^2=\theta_2^2\) this is \(c=-C\)". This is the same juxtaposition that produced the original error. Required action: add a wording-only signpost at L2291 naming the condition that defines the space. See Corrected snippet R3.

**F2. MAJOR — payload ambiguity that reopens an established result and asserts the open fork.** Location: `proposals/247-b-stationarity-first-number/payload_r1.tex` L46-50; proposal-r1.md L56-57 and L421-426. Reason: "it does not determine whether the one-parameter family \(P=\tfrac12 A_1(\mathbb I+\lambda A_1)\) lies in the solution set" reads, against appH L2263-2267 ("\(G_1=A_1^{-1}\) invertible makes the solution set exactly the one-parameter family"), as if an established result were in doubt; "the solution set" is undefined inside the payload. And "The polynomial family and the branch-locus support are alternative presentations of the solution family" asserts that the two are presentations of one family, which is exactly the shape fork the manuscript records as OPEN (appH L2269-2272: "whether the indicated \(P\) lies in the family is not determined here"; proposal claim table L304 "the shape fork is open"). Required action: reword to name the open question without asserting the equivalence. See Corrected snippet.

**F3. MINOR — notation collision.** Location: `payload_r1.tex` L6-7. Reason: the payload introduces \(g_1,g_2\) for the block metric values; \(g_2\) is already used in the same appendix at L6221-6233 for an unrelated finite part of \(\langle(v^0)^4/(v\cdot v)^2\rangle\), where the text already warns that "\(g^2\) is its square, not the coupling". The proposal's own Decision 7 declines to reuse \(b\) for exactly this reason. Required action: write the diagonal explicitly and drop \(g_1,g_2\).

**F4. MINOR — reproduction-pack count wrong.** Location: `proposal-r1.md` L502; `guard-run-r1.txt` L3-24. Reason: the pack says "(21 controls, all FIRED)"; the kit's positive controls for this payload return **22**, none dead. Required action: correct the count to 22, or delete the count.

**F5. MINOR — citation range loose.** Location: `proposal-r1.md` L50 and L621 cite "appH L2745-2758" for the named missing datum. Reason: the sentence that records the inputs as not supplied is appH **L2753-2758**; L2745-2752 is the preceding equivalence and the replica-formula caveat. Ledger `## 246` cites L2753-2757. Required action: tighten to L2753-2758 in the proposal and any frontier record. No manuscript impact (the payload cites no line numbers).

**F6. MINOR — "exactly 3 bridge lines" overstates completeness.** Location: `proposal-r1.md` L44-48 and L222-257. Reason: the figure is an artifact of the four chosen object-2 strings. With a broader chart-side vocabulary I get 6 broad-intersection lines: appH L3469 and L6388 (\(A_1\)/\(\Theta\) — both name collisions: connection components and fuzzy-sphere matrix coordinates), L3177 (\(Z_n\) with \(\delta G\), \(\varpi\), \(\delta\rho\), "First-order area response"), L2763, L3097, L3424 (\(Z_n\)/\(\Theta\)). I inspected all six; none supplies a realization map for \(B\) or \(P\), so the substantive negative survives broadening. Required action: none in the manuscript, but any "exactly 3" figure that reaches `reports/ledger.md` or `reports/graph/frontier.yaml` must carry its hypothesis class (the object-1 and object-2 string lists).

**F7. MINOR — reported line total inflated.** Location: `gapscan247.py` L61/L83; proposal-r1.md L44. Reason: `split('\r\n')` on a CRLF-terminated file yields a trailing empty element, so "total lines: 17092" is 30 too high — the true count across the 30 files is **17,062** (I verified: 30 files, none LF-only, 17,062 CRLF-aware lines). The matching is unaffected (empty strings match nothing), but the proposal's quoted "17,092 CRLF lines" is wrong. Required action: fix the count in the script's report or in the proposal text.

**F8. MINOR — unconditional phrasing on a finite-text negative.** Location: `payload_r1.tex` L52-53, "no map between the two is given in this appendix". Reason: the evidence is a line-local string scan, not a proof of absence. The proposal correctly classes this as not a proof of impossibility (L303) and Decision 5 states the limit, so this is phrasing only. Suggested: "is recorded in this appendix". Optional.

**Not findings, recorded for the record.** Decision 4 (no third edit at appH L3159) is sound: L3159's "and \(\delta G\) is traceless" is locally justified by its own preceding clause "Since \(\sqrt G=\rho^2\), these are the variations at fixed \(G\)-volume density", and L3381 exhibits a \(G\)-traceless, non-ordinarily-traceless \(\delta\rho=0\) direction. L3159 stays ambiguous, but Edit 1 is the only place the trace type is pinned. The bounded no-go at L2295-2310 is unaffected by the correction, because its statement is a \(\delta\rho=0\) statement and the corrected mode is the \(\delta\rho=0\) one.

## Scope of what is established

**Established (DERIVED, within stated hypotheses).** On the counted chart family at appH L2274-2293, the recorded constraint \(c=-a-\tfrac{t}{2}b\) is equivalent to the vanishing of the ordinary coordinate trace, not of the \(G\)-trace; the \(G\)-trace condition \(\operatorname{Tr}(G^{-1}\delta G)=\theta_1^2(2a+tb)+2\theta_2^2c=0\) is a different linear condition, coinciding on the family only at \(\theta_1^2=\theta_2^2\); the fixed-volume constant mode is \((C,0,-\theta_1^2\theta_2^{-2}C)\), and the mode \((C,0,-C)\) recorded at appH L2293 and ledger `## 246` L8577-8578 is the ordinarily-traceless mode. Transversality is \(\theta\)-independent and both closures leave one free function plus one constant mode. The corroboration at appH L3381 is a \(G\)-traceless, non-ordinarily-traceless \(\delta\rho=0\) direction, independently re-derived.

**Conditional.** The gapscan negative result holds only within the stated object-1 and object-2 string lists and line-local co-occurrence. It is a statement about the recorded text, not a proof that no realization map exists.

**Still OPEN (and not closed by this package).** Problem B's target is untouched: deriving fixed-volume tensor-block stationarity *from the microscopic action* remains an unresolved step. The chart-to-matrix dictionary is missing. The shape fork (whether the branch-locus-supported \(P\) is a member of \(P=\tfrac12A_1(\mathbb I+\lambda A_1)\)) is OPEN. The all-\(B\) criterion's application to a \(B\) representing the tensor block is not supplied. Even a successful derivation here would be DERIVED only after Problem A (ch17 L674-676). No label, priority or completion classification changes.

**Avenues that could still favour the derivation, ranked** (per the 2026-10-15 directive; I rank, I do not originate):

1. **Supply the explicit form of the branch-locus-supported \(P\) in the block class and test membership in \(P=\tfrac12A_1(\mathbb I+\lambda A_1)\).** Most promising: it is the only positive-aimed route that attacks a named open fork with the machinery already in the appendix, and it needs no new core assumption. This is the proposal's own avenue (1), and I agree with its ranking.
2. **Record the map from the auxiliary scaffold \(g^{(0)}\) to the emergent metric together with the corresponding area variation**, the two of the three inputs named as missing at appH L2753-2758. This is the upstream gating step for B, per the derivation-first directive; it is also the step that would turn the corroboration at L3381 from an existence example into a computable one.
3. **Construct a chart-to-matrix realization of a tensor-block deformation**, i.e. operators \(A_n,G_n,B,P\) whose first-order response reproduces a given \(\delta G\). Highest payoff, highest risk: the proposal correctly notes this would introduce a new core object, so it is an author-level scope question, not a routine one.
4. **Relax the rotation-invariance hypothesis** on the counted family (the \(c=-a-\tfrac{t}{2}b\) closure and the transversality solve both assume the isotropic ansatz \(\delta G_{ij}=a\delta_{ij}+b x_ix_j\)). A \(\theta\)-dependent generalization would widen the space over which the fixed-volume condition can be tested. Not explored here; correctly out of scope for this package.
5. **Relax the fixed-volume requirement to a specified volume functional other than \(\sqrt{\det G}\)** (e.g. a conical or branch-weighted volume). The correction shows the choice of functional is load-bearing for which constant mode survives; a different weighting could favour a mode the microscopic operators do single out.

## Recommended disposition

**Revise, then integrate.** Do not integrate as-is. Apply the wording corrections F1-F3, fix the pack records F4-F7, and re-run the whole reproduction pack plus the out-of-repo certificate before integration: any change to the payload or to R2/R3 invalidates the current intermediate hashes, the POST pin `b3da3240...` / 1,400,025 B, and the `CERT PASS`, all of which must be regenerated. Per the item-246 precedent the generator's PRE pin stays `df10164a...` / 1,396,124 B; record both old and new POST hashes.

Bookkeeping for the orchestrator, not for me to do:

- **Ledger erratum for `## 246`.** Ledger `reports/ledger.md` L8577-8578 records "(a,b,c) = (C,0,-C), the 'constant relative rescaling of the two blocks' of appH L3090" — the superseded value. An erratum line should be appended to the `## 246` block (do not rewrite it) recording that item 247 supersedes it, with both appH line references.
- **Frontier.** If any "exactly 3 bridge lines" figure is written to `reports/graph/frontier.yaml`, carry the object-1 and object-2 string lists with it (F6).
- **No `## 247` block exists yet**; the ledger is at `## 246` (8,699 lines, `c7e412cd...`).

## Milestone and flag reasoning

**MILESTONE: M3.** MILESTONE.md trigger 3: "Finds that an already merged or accepted claim is wrong (error in a merged paragraph, a sign/factor error, a false implication). This stops the loop immediately, regardless of other progress." The erroneous identification is in integrated text (appH L2283-2285 and L2293, ordinal 161), it is a false implication rather than a cosmetic slip — the paragraph at L2299-2301 makes a \(\delta\rho=0\) statement about a direction that is not \(\delta\rho=0\) off isotropic — and I verified it independently. This is **not** the researcher's "Routine" assessment; my independent judgement differs. Triggers 1, 2, 4 and 5 do not fire: no critical-path step is derived, the gapscan does not rule out a mathematical class of routes (it is a statement about the recorded text), no label is proposed, and no core object is introduced.

**Because M3 fires, CLAUDE.md source-reading rule 3(b) makes a full semantic scan of every `chapters/**/*.tex` file mandatory before the milestone verdict is recorded, and I did not perform it.** My M3 is therefore a verified finding plus a trigger judgement, not a completed milestone verdict: the orchestrator should dispatch the full-scan pass (the ledger already schedules 3(a) at ordinal 163, so the two can be combined) before recording the milestone digest. I have not claimed a full scan.

**FLAGS: PRIOR-CLAIM-ERROR** — a previously merged claim (appH L2283-2285, L2293, and ledger `## 246` L8577-8578) is wrong, and the error was introduced by a prior gatekeeper mandate (item 246 review-r1 findings F-G and F-A), so the same mandate should be checked wherever it was applied elsewhere.

**FLAGS: RESEARCHER-DECISION** — F1-F3 are wording and notation choices that change no status, priority, completion label, Chapter 17 scope, critical-path set, core assumption or merged text beyond the item's own insertion. I give recommended text below, but the researcher must produce the exact bytes, regenerate the pack and re-certify. Options for F1: (a) the minimal in-line signpost R3 below; (b) move the resolving paragraph to immediately after L2293 instead of after the no-go, at the cost of the payload's "the bounded no-go recorded above" phrasing; (c) leave as-is and accept the juxtaposition — I do not recommend (c), since it recreates the condition that produced the error. For F3: (a) drop \(g_1,g_2\) in favour of the explicit diagonal (recommended, consistent with Decision 7); (b) rename to \(\gamma_1,\gamma_2\).

## Corrected snippet

All three corrections are wording-only and need no new physics and no new assumptions.

**R3 (F1) — fourth exactly-once in-line edit.** Does not overlap R2's anchor.

OLD (appH L2290-2291, CRLF):
```
and constant \(C\); the fixed-volume, transverse, rotation-invariant tensor-block\r\ndeformation space is one free function
```
NEW:
```
and constant \(C\); imposing the \(G\)-trace condition in place of the\r\nordinary one, the fixed-volume, transverse, rotation-invariant tensor-block deformation space is one free function
```

**F2 — payload "Second" limit, `payload_r1.tex` L46-50.** Replace:

```
Second, it does not determine whether the one-parameter family \(P=\tfrac12 A_1(\mathbb I+\lambda A_1)\) lies in the solution set, and the polynomial family and the branch-locus support are alternative presentations of the solution family.
```

with:

```
Second, it does not resolve the shape fork recorded above: whether the \(P\) supported at the branch locus in this class is a member of the one-parameter family \(P=\tfrac12 A_1(\mathbb I+\lambda A_1)\), which is the solution set of the all-\(B\) criterion, is not determined here because the explicit form of that \(P\) is not given.
```

**F3 — payload opening, `payload_r1.tex` L6-7.** Replace `With \(G=\operatorname{diag}(g_1,g_1,g_2,g_2)\), \(g_1=\theta_1^{-2}\) and \(g_2=\theta_2^{-2}\),` with `With \(G=\operatorname{diag}(\theta_1^{-2},\theta_1^{-2},\theta_2^{-2},\theta_2^{-2})\),` and carry the same substitution through the corroboration sentence (write \(F^2\) and \(\beta^2\) for the two block values rather than \(g_1,g_2\)).

**F7 — `gapscan247.py` L61/L83.** Either report `total lines` as the count of CRLF-terminated lines (17,062) or label the printed figure as including one trailing empty element per file; then correct proposal-r1.md L44.

Relevant absolute paths: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\247-b-stationarity-first-number\proposal-r1.md`, `...\payload_r1.tex`, `...\make_payload247r1.py`, `...\gapscan247.py`, `...\verify247.py`, `...\verify247b.py`, `...\appH-spliced-r1.tex`, `...\guard-run-r1.txt`, `...\splice-report-r1.txt` (stale relative to `guard-run-r1.txt` — regenerate or delete), `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex`, `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch17-agenda.tex`, `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\246-b-tensor-block-stationarity\review-r1.md`, `C:\Users\redgi\Projects\namcg-lab@gpu\reports\ledger.md`, `C:\Users\redgi\Projects\namcg-lab@gpu\MILESTONE.md`.
