VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: improving | OPEN: 0/1

## Verdict

The round-2 corrections close all four round-1 major findings and all five minor findings, the three gatekeeper snippets are applied verbatim, no new mathematics was introduced, and the anchor is re-pinned and independently cross-checked against the ledger — but r2 promoted one rank-4-specific quantitative clause into the headline of Result 2 for "every class", where the stated hypothesis class (H4) does not support it, and three internal cross-references plus the proposal-302 comparison carry citation errors that must be fixed before acceptance.

## Source reading

**Digest + targeted reads. No full scan is claimed; the protocol-3(a) literal full scan remains UNDISCHARGED and stays re-pinned to ordinal 230 (last literal full scan: ordinal 222 / gk310).** This package is `STRUCTURAL` and touches a scope statement, so rule-3(c) applies; I used the accepted substitute — targeted full reads of every passage relied on plus tree-wide contradiction greps — and did not discharge the literal debt.

- **Anchor re-pinned directly, not via `DIGEST CURRENT`** (permanently dirty tree). `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/appH-microscopic-proofs.tex`: sha256 `5be30a0035bd9fbe4273b8cfdeb64edf296c691954a805bcd52b66d70e221a2a`, 1,797,401 bytes, CRLF 10792, bare LF 0, no BOM. Cross-checked independently against `C:/Users/redgi/Projects/namcg-lab@gpu/reports/ledger.md` L9878, which records the item-229 POST pin as the same sha256 / 1,797,401 B / CRLF 10,792 / 0 bare LF. The pack's pin constant is therefore ledger-anchored, not merely self-consistent.
- **Read in full this round:** `proposals/319-route-a-assumption-dictionary/proposal-r2.md` (783 lines), `proposal-r1.md`, `review-r1.md`, `core-register-319.md`, `check_319.py`; `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/302-a-route-a-dictionary-scoping/proposal-r2.md` (Result 1 L41-45, Result 2 L46-53, section 1 L200-206, Negative results L123), `proposal-r3.md` and `review-r3.md` (targeted, for the (Phi) treatment); `MILESTONE.md` (full, re-read this round for a fresh trigger judgement).
- **Targeted full paragraph reads (working tree, not HEAD):** appH L11-24 (Problem A ledger label), L178-199 (rank-4 stationary point, `Pf Theta`, "bivector has size l r", "rank 4 needs an infinite-dimensional Hilbert space", the matrix-integral-selection disclaimer), L640-649 (to test 302's `appH L642-646` pointer), L668-677 (the incompatibility-locus paragraph, legs (i)-(v) and its hypotheses-and-limits clause, verbatim), L8156-8160 (the `S_matter` placeholder at L8158), L3514-3525 (the Missing step and the A-302-2 carrier clause), L10671-10676 (the kinetic-sign no-go paragraph); ch03 L226-243, L278-312, L340-384; ch17 L385-392.
- **Records:** `reports/graph/frontier.yaml` L20-37 (live `recommended_dispatch_post329`), L83-93 (`recommended_dispatch_post302`), L2110-2133, L5178-5200; `reports/ledger.md` L9745-9780 and L9874-9890 (byte-accurate, split on `\n` only — the file holds 4 lone CRs, which is what produced my own round-1 off-by-4 artifact).
- **Unreadable files:** none.

## Claim under review

Round 2 of a `STRUCTURAL` (author-only) package making three claims and one non-claim, all about **Problem A / route (a)**:

1. **Scoping:** the Missing-step route (a) at appH L3516-3523 decomposes into five named supplies O1-O5 (O5 being the A-302-2 carrier clause) plus the assumption's own kinetic-sign clause; per-obligation supply verdicts are corpus facts with per-class scope.
2. **Bounded negation of O5's left-action half**, under hypothesis class (H1)-(H4), with two explicitly separated conclusion types: an established bounded negative under (H1)+(H3a or H3b)+(H4), and a corpus-absence claim under (H3c); plus the origin half having "no candidate specified in the integrated corpus".
3. **A recorded structural gap / underdetermination** in the route structure (re-headed from r1's "inconsistency"), with options R1-R4 and the author choices alpha/beta/gamma/delta.
4. **No closure, no label change.**

Original target and current status, quoted verbatim from the problem-ledger appendix (`C:/Users/redgi/Projects/namcg-lab@gpu/chapters/appH-microscopic-proofs.tex` L16-17):

> `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.`
> `Completion: PROGRAMME CONDITIONAL.`

and from `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/ch17-agenda.tex` L388:

> `\emph{OPEN; CRITICAL PATH for the matrix-derived label.}`

`Status: OPEN. Priority: CRITICAL PATH.` The scope qualifier is load-bearing and is retained verbatim by the package: a scope-limited Presentation-B model may retain `ass:dictionary` and claims no derivation from the matrix model (appH L22-24; ch17 L389-392), and ch17 item 1 requires the dictionary derived or the chains re-derived, with "Renaming the same map does not meet this item" (ch17 L721-723).

## Checks performed

**Reproduction pack (re-run independently, in the proposal folder).** `python -I check_319.py` -> 45 PASS, `TOTAL FAILURES: 0`, EXIT=0; output byte-identical to the saved `check_319_r2_output.txt`. The script is read-only over `chapters/` (verified by reading it: `read_bytes()` only, no write path). No DEAD control.

**Shared tooling.** `python -I scripts/payload_kit.py selftest` -> `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`. No generator, no payload and no spliced file exist in this package, so `payload_kit cert` is not applicable; `citecheck.py` is not applicable (no new or changed BibTeX record — section 7 correctly states that the only literature referenced is manuscript-internal labels plus Kontsevich formality at appH L170 and `Chatzistavrakidis2011` at appH L178, both as they appear in integrated text); the right-margin build check is not applicable (no LaTeX payload, no `chapters/` edit). I confirm those three non-applicabilities are genuine, not a way of dodging a check.

**Anchors and citations re-verified against the live tree.** All four `check_319.py` anchors and the 25 labels and 10 quoted phrases pass. I additionally spot-checked the load-bearing line cites directly: appH L8158 (`S_matter` "a symbolic placeholder that has never been specified") exact; appH L3516-3523 (route (a) plus the A-302-2 carrier clause "and that supplies the Presentation-A carrier, that is the origin in the matrix model, of the field \(\Phi^I{}_A\) ... with its left action in Equation~\eqref{eq:Dmu-Phi}") exact; appH L10673-10674 (kinetic-sign no-go paragraph) exact; appH L674 legs (i)-(v) and the hypotheses-and-limits clause exact; appH L182/L186 (`Pf Theta = l^2(x_2^2+x_3^2)`, "The bivector has size \(\ell r\)", "the semiclassical regime is \(r\gg\ell\)") exact; `reports/graph/a-closure-audit-20261227.md` L108 ("OPEN; no source-named decomposition beyond the kinetic-sign exits avenue") exact.

**Independent re-derivation of the five legs** (mandatory; the pack does not substitute). I re-derived each by hand against the corpus text:

- (i) Pointwise mismatch. The exact commutator identity on the supplied classes is `[X_k, Q(f)] = i Q(Theta_kl partial_l f)` with zero remainder (appH L214; L242-250 per-order vanishing; appH L670(i) states it as "the symbol \(\mathrm{i}D_k\) ... and zero remainder"). The printed symbol adds the zeroth-order left multiplication `C_k = Theta_kl A^l`. At order `Theta^0` the matching forces `C_k Phi = 0` wherever the class contains fields with `C_k Phi != 0`. appH restricts to fields with `partial_k Phi = 0`; the slowly varying class contains nonzero constants, and under (H2) it contains `I`, so `C_k Phi != 0` is available whenever `C_k != 0`. Holds under (H1), (H2), (H3a)/(H3b). **Confirmed.**
- (ii) Derivation defect. `L_k(Phi) = C_k Phi` gives `L_k(Phi_1 Phi_2) - L_k(Phi_1)Phi_2 - Phi_1 L_k(Phi_2) = C_k Phi_1 Phi_2 - C_k Phi_1 Phi_2 - Phi_1 C_k Phi_2 = -Phi_1 C_k Phi_2`, matching appH L671-672 exactly. Derivation-ness forces the defect to vanish; at `Phi_1 = Phi_2 = I` it equals `-C_k`, so `C_k = 0`. (Equivalently, via `L_k(I) = C_k`: derivation + `Phi_1 = I` gives `C_k Phi_2 = C_k Phi_2 + C_k Phi_2`.) **This step requires the unit in the class — exactly what F2 identified and what (H2) now supplies. Confirmed.**
- (iii) Nondegenerate locus. For a 4x4 real antisymmetric matrix `det Theta = (Pf Theta)^2`, so `Pf Theta != 0` iff `Theta` is invertible, iff `Theta^sharp` is invertible; `C_k = 0` for all `k` is `Theta A = 0`, hence `A = 0`. Holds under (H4) alone. **Confirmed.**
- (iv) u(1) sharpness. Central sector `A^l = a^l I`: the printed term is `phi Theta_kl a^l I`, which no commutator produces (appH L674(iv), L8169). Needs only `Theta != 0`. **Confirmed.**
- (v) No semiclassical suppression. appH L674(iii) derives `sum_k C_k^dagger C_k = l^2 r^2 sum_l A^{l dagger} A^l` from "the recorded identity \(\Theta(v)^{\mathsf T}\Theta(v)=\ell^2(v_2^2+v_3^2)\) times the unit matrix at \(v=x\)", i.e. from `Theta^T Theta = l^2 r^2 I`. **I checked this numerically and it is not a consequence of (H4).** With canonical antisymmetric blocks `(b1, b2)` and `l = r = 1`: `(b1,b2) = (1,1)` gives `sum|C_k|^2 = 3.947438 = (lr)^2 sum|A_l|^2` (equal); `(b1,b2) = (1,2)` gives `4.910602` vs `2.355755` (unequal, though `Pf = 2 != 0`); `(0.5, 2)` gives `29.196137` vs `12.421141`. The identity holds **iff the two canonical blocks are equal**, which at the rank-4 stationary point is the recorded statement "The bivector has size \(\ell r\)" (appH L186), not nondegeneracy. This is the basis of finding M1.

**Token-level diff r1 -> r2** (whitespace-normalised, math-expression sets). Every mathematical expression in r2 has an r1 counterpart except the (H1)-(H4) block (my r1 snippet, applied verbatim — confirmed programmatically identical for the hypothesis-class and Conclusion snippets, and identical for the Result 3 snippet modulo code-fence indentation) and the citation `Pf Theta = l^2 (x_2^2 + x_3^2)` (a verbatim quote of appH L182). **No new equation, no new assumption, no new derivation step.** The one genuinely new *claim* in r2 is the Result 2 suppression clause, which is finding M1.

**302 relationship (the flagged deviation) — adjudicated in the originator's favour on the facts.** My round-1 m3 phrasing "302 contained neither" was imprecise and the originator's correction is right. `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/302-a-route-a-dictionary-scoping/proposal-r2.md` Result 1 (L41-45) does contain the lettered list "(M) ... (K) ... (H), (W), (C) and (Err); the Presentation-A carrier of Φ^I_A and of its left action (Φ) ... It is not listed in the audits"; Result 2 (L46-53) carries per-clause supply verdicts; section 1 (L206) states "(Φ): none."; Negative results (L123) states "No integrated or newly derived statement in the classes read supplies (Φ)."; and 302 carries a bounded (K) no-go. My r1 grep missed this because 302 writes the Greek `(Φ)`, not `(Phi)` — a tooling miss on my side, not an originator error. The narrowed novelty claim (three artefacts) is **accurate and neither under- nor over-claims**: 302 has no hypothesis class, no obstruction legs and no class-level negation for (Φ) in either r2 or the later r3, and 302's route-(a) cites pre-date the A-302-2 integration (302 cites appH L3061-3067 / L3062-3065; the integrated clause is now at appH L3516-3523, landed via ledger item 218). Two citation imprecisions remain (finding m3 below).

**gamma and alpha credits verified.** gamma is the already-adopted A-302-1 R0: ledger L9751 verbatim "A-302-1: R0 adopted now (keep the core; pursue A by route (b)). R1c retained as a live candidate, revisited after T1(0) (sign s); R2 not taken. No core change, no label change." alpha is substantially the gated frontier edge `A.route-a.core-ebar-Thetabar-coupling-via-Phi` (frontier L5181-5199, `state: blocked-by:author-decision-A-302-1-and-A-302-2`, standing obstruction "no current core equation couples the vacuum point to Theta-bar"); A-302-1/2/3 are all ruled (ledger L9751-9753), so the gate is discharged in substance. The frontier edge's own `state` field has not been updated — that is planner bookkeeping, not a claim by this package.

**Retracted ledger cites unchanged and correct.** Ledger L9750-9753, L9761-9763, L9772 all resolve exactly as the package cites them. The apparent off-by-4 was my own universal-newline artifact from 4 lone CRs in `reports/ledger.md`; the package's cites must not be "corrected".

**No label change anywhere.** "Status-label recommendation: **None**" (L665-670); Problem A quoted verbatim as OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL; the contingent delta paragraph "would change no definition, assumption or status label" (L586); retirement/redaction list none, and no proposal to retire the A-302-2 carrier clause. All four options preserve C1-C7, with C1 (spacetime and metric emergent) preserved by derivation under every option and no option classified as excluded. **No emergent-to-fundamental drift anywhere in r2.**

**Milestone assessed fresh** against `MILESTONE.md`, which I re-read this round (the originator had relied on my r1 reasoning rather than re-reading it). Trigger 1: nothing new is derived. Trigger 2: the no-gos are already integrated (appH L670-674, L8168-8169) and no route the manuscript keeps open is ruled out — route (a) stays open and five open avenues are listed; this is a "restatement with sharper scope", explicitly not a milestone. Trigger 3: no merged or accepted claim is wrong; the m3 deviation corrects a *review* statement, not manuscript text. Trigger 4: no status/priority/completion change. Trigger 5: the package is titled `[STRUCTURAL - author only]` but proposes **no** structural change and no scope change — "nothing is edited" (L538), delta is contingent, alpha is held, beta is not recommended. **MILESTONE: none**, independently confirmed.

## Findings

**M1 — major. Location:** `proposal-r2.md` L53-58 (Result 2 headline) and L342-345 (leg (v)), with L296-299 ((H4)).
**Finding:** Result 2 states the negation as holding "in every class where O1-O4 are supplied only where `A = 0`; the failure carries no semiclassical suppression and survives `r >> l`". The suppression clause is a rank-4-background statement. It rests on `Theta^T Theta = l^2 r^2 I` (appH L674(iii)), an isotropy/equal-block property of that background (appH L186 "The bivector has size \(\ell r\)"), which (H4) as stated (`Pf Theta != 0`) does **not** imply — verified numerically above (`(b1,b2) = (1,2)` has `Pf = 2 != 0` and fails the identity). The package's own O3 ledger row (L235) places `r >> l` only in the rank-4 column (citing appH L186, L236-240), so the headline contradicts the ledger. The clause is also new in r2: r1's Result 2 (L21-30) carried no suppression claim; r1 had it only as leg (v) with the appH L674(iii) attribution. A contributing mechanism is a numbering collision the package never flags: 319's own legs (i)-(v) are **not** appH L674's (i)-(v) — 319 splits appH's (iii) into its (iii) and (v), and omits appH's (v) (the rank-2 zero-defect subclass), which appears instead at L296-299 and L389-391. So bare references to "legs (iii) and (v)" at L297 and in the per-class note are ambiguous between two different lists.
**Reason:** the central negation (legs (i)-(iv), giving `A = 0`) needs only (H1), (H2) and (H4) and is sound; leg (v) is an additional quantitative observation whose hypothesis is stronger than (H4). Attaching it to "every class" over-claims the scope of a no-go, which is the specific failure mode this review exists to catch.
**Required action:** scope the suppression clause to the rank-4 background and separate the isotropy hypothesis from (H4); disambiguate the two leg enumerations. Corrected text is supplied below. **This does not affect the central negation, the Conclusion snippet, or any option.**

**m2 — minor. Location:** L28, L36, L41.
**Finding:** three stale cross-references to the kinetic-sign section as "section 4". r2 inserted a new "### 4. Relation to proposal 302..." and pushed the kinetic-sign interaction to "### 5."; L224 and L486 were updated correctly, L28/L36/L41 were not.
**Required action:** change those three "section 4" to "section 5".

**m3 — minor. Location:** L417.
**Finding:** dangling cross-reference — "Choosing gamma in section 8 therefore authorises nothing new". The package has no section 8; the gamma option is at L695-699 under "## Author decision needed".
**Required action:** replace "section 8" with "the option list below".

**m4 — minor. Location:** L429-434 (and L633 in Decisions Taken).
**Finding:** the 302 comparison collapses four locations into "302 `proposal-r2.md` Result 2" and moves one verdict onto the wrong obligation. The lettered list including (Φ) is 302 **Result 1** (L41-45); "(Φ): none" is 302 **section 1** (L206); the absence statement is 302's **Negative results** (L123). More substantively, "(Err) exact at the constant block" is not 302's (Err) verdict: 302 Result 2 L48 says "(Err): in the flat Abelian class the first correction is Θ³ with coefficient −i/24, and on the rank-4 Weyl algebra it is exactly zero at every order" — (Err) is *not* exact in the flat Abelian class. "exact at the constant block" is 302's **(M)** verdict (section 1, L203). Since section 4 exists precisely to state the relationship to 302 precisely, a misquote of a prior accepted package's verdict is the one thing that section must not contain. It happens to understate 319's increment, but the author cannot tell from the text which parts are 302's and which are 319's.
**Required action:** correct the locations and the (Err) clause (text supplied below). Optionally add one sentence noting that 302's later round (`proposal-r3.md`, accepted at M5 per `review-r3.md` L1) develops (Φ) as the candidate mechanism for a core coupling of the vacuum frame to Theta-bar, "subject to the shift symmetry at appH L7700" (`review-r3.md` L118), as a conjecture (r3 L248) — that is the **origin** half, which this package's left-action negation does not touch, and it is the half the frontier edge carrying alpha names as its candidate.

**m5 — minor (carried from r1). Location:** L697-698 (gamma bullet), L173 (Source reading).
**Finding:** the gamma bullet says gamma is "consistent with the current frontier dispatch (items 226-229 are route-(b)-lineage; growth control is the recorded upstream gating step)", and Source reading cites the `recommended_dispatch_post302` block at frontier L85-91. The live dispatch block is `recommended_dispatch_post329` at frontier L20-34, whose `next_1..next_10` are the omega-epsilon / first-order edges. Of the cited ledger items, 226 is explicitly route-(b) sub-problem 2, but 227-229 are the omega-epsilon first-order chain, which the frontier records as the first-order Gaussian chain whose recorded upstream gating step is growth control with the criterion **not met** at item 228. "Route-(b)-lineage" is loose for 227-229 and the dispatch block cited is superseded. No claim in the package rests on this; gamma's justification is A-302-1 R0 (ledger L9751), which is exactly right.
**Required action:** cite the post-329 block, or drop "consistent with the current frontier dispatch" and rest gamma on A-302-1 alone.

**m6 — minor (carried). Location:** `core-register-319.md` L11 and row 1.
**Finding:** the register header states "Rows 1, 2, 5-8 and 11 are unchanged from round 1", but row 1 now carries F2 wording ("The assumption is existential over fields; product-level consumption (appH:670(ii)) is what places it on a class"). Either the header note is incomplete or row 1 was edited. Separately, the register was updated in place, so the r1 bytes are not preserved; the audit trail rests on the quotations in `review-r1.md` and the summary table in `proposal-r1.md`.
**Required action:** correct the header note to include row 1, or confirm row 1 is genuinely unchanged. Record both hashes if the register is edited in place again.

**m7 — note, gatekeeper-owned. Location:** L296-299 ((H4)) and L342-345 (leg (v)).
**Finding:** the gap behind M1 originates in **my own round-1 snippet**, which stated (H4) as `Pf Theta != 0` and said "Without (H4) legs (iii) and (v) do not apply" without separating the isotropy identity that leg (v)'s quantitative conclusion needs. The originator was instructed to use the snippet "as supplied, without re-wording" and did so. I own this; it is not an originator error. The originator's only new error is promoting the clause into Result 2's headline for "every class".
**Required action:** none on the originator beyond applying the M1 correction, which amends my snippet.

**No blocking findings. No PRIOR-CLAIM-ERROR:** nothing merged or accepted is wrong; my r1 m3 phrasing was imprecise but targeted a review statement and an audit report, neither of which is manuscript text.

## Scope of what is established

**DERIVED (established, unconditional within its stated hypotheses).** Under (H1) unital exact product preservation, (H2) product-level consumption on the slowly varying matrix-valued field class with the unit in the class, (H3a) or (H3b) exact or derivative-type remainder, and (H4) `Pf Theta != 0`: the left-action half of the carrier clause O5 is unattainable in every class where O1-O4 are supplied on a nondegenerate bivector — `eq:Dmu-Phi` is realizable only where `A = 0`. This is a synthesis of integrated results (appH L670-674, L8168-8169), re-derived by hand by the gatekeeper at r1, re-confirmed against the corpus text at r2, with the rank-4 defect identity additionally checked numerically at r2. Legs (i)-(iv) need only (H1), (H2), (H4).

**DERIVED but background-specific (not a consequence of (H4)).** On the rank-4 stationary point, where the recorded isotropy `Theta^T Theta = l^2 r^2 I` holds (appH L674(iii), L182, L186), the failure carries no semiclassical suppression and survives `r >> l`. See M1.

**CORPUS-ABSENCE claims (not theorems).** Under (H3c): the left-action half is not supplied by anything in the integrated corpus. The origin half of O5: no candidate is specified in the integrated corpus (appH L8158 direct; ch03 L182-186 supports only "enough for now"). The O3 verdict: no dynamical continuum limit is supplied (the rank-4 background is not shown to be selected by the matrix integral, appH L194; no noncentral condensate is exhibited, appH L176). These are absence claims over the integrated corpus as read at the pinned tree state, not proofs that no such object exists.

**ESTABLISHED corpus facts.** The O1-O5 decomposition keyed to appH L3516-3523; the per-obligation supply verdicts with their per-class basis and scope clauses; the recorded structural gap / underdetermination (appH L8158, L8165-8166, L8168; ch03 L301-305, L353-357).

**CONDITIONAL.** The consequences of options R1-R4 and of alpha/beta/gamma/delta are conditional on author decisions, each cited to its source passage.

**OPEN — the original target is not closed.** Full route (a) as approved remains OPEN under the old core and under every option (rule 3). `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` (appH L16-17, verbatim). ch17 item 1 requires `ass:dictionary` derived or the chains re-derived; "Renaming the same map does not meet this item" (ch17 L721-723). Neither is achieved. A bounded negation of one clause of one route bounds the route, not the problem.

**Still open after this package (the package's own record, which I confirm):**
1. O5's left-action half — unattainable in every supplied class on a nondegenerate bivector under (H1)+(H3a)/(H3b)+(H4), unsupplied under (H3c).
2. O3 — a dynamical continuum limit, supplied nowhere.
3. The kinetic-sign datum — a datum on real quadratic transfer data (appH L10673-10674); A-303-1 flip not authorised (ledger L9762).
4. The origin half of O5 — no candidate specified; a specified matter sector is open but would have to be derived, not put in by hand (ch03 L301-305).

**Relaxations that could still favour the infrared / full-GR derivation, ranked** (per the 2026-10-15 directive; I list these and rank them, I do not originate them):

1. **R1 / alpha — specify the matter sector (a derived Presentation-A origin for `Phi^I{}_A` and its action).** The only relaxation addressing *both* halves of O5 without weakening the dictionary, and the only one that makes O5 a genuine derivation target while leaving `ass:dictionary` intact. It is also the frontier carrier edge (`A.route-a.core-ebar-Thetabar-coupling-via-Phi`, gate now discharged) and, if it finds a core coupling of the vacuum frame to Theta-bar, it triggers the A-303-1 revisit clause (ledger L9762) — which is the single highest-leverage opening for the full-GR derivation, because that coupling is 302's recorded N1 obstruction. Costs: largest structural change; enters the D/D1 selection underdetermination (appH L8165-8166: closing the selection "would require an explicit `S_matter` or lift"); circularity risk if the carrier is supplied by hand, which ch03 L301-305 warns against and ch17 item 1's renaming clause would reject. **Most promising.**
2. **Relaxation of (H4) itself — degenerate-bivector classes.** appH L674(v) records zero defect for kernel-valued connections on rank-2 bivectors, and 319's "What is NOT excluded" item 5 correctly leaves open whether any supplied class offers O1-O4 on a degenerate bivector. This removes a hypothesis rather than adding structure, so it is the cheapest within-core move. I rank it second but with a caveat the package does not state: a rank-2 bivector in four coordinates makes the emergent bivector degenerate, which likely undercuts the nondegenerate reading the dictionary and the metric reconstruction depend on, so I expect it to yield a constraint rather than a success.
3. **The route-(b) line the author has already adopted (gamma).** Not a relaxation of the O5 negation, but the currently dispatched work and the recorded upstream gating step of the first-order Gaussian chain is growth control (item 228, criterion not met). Given A-302-1 R0, this is where the mission is actually advancing; ch17 item 1 can be met by re-deriving the consuming chains, with R-b1 (Presentation-A algebra on nonconstant backgrounds) and R-b2 (error-controlled `H_D` / `U_ent` identification) still open.
4. **R2 / beta — adjoint re-reading of the connection action.** Recorded as a representation datum (appH L8168). Removes the legs for the printed action but leaves the embedding ansatz as input, changes the quartic gauge coupling to `Tr([A,Phi][A,Phi]^dagger)`-type (appH L8169), and does not supply the origin of `Phi`. Low value for the target; churns the ch05/ch08/ch10 consumption chain.
5. **R3 — relax unitality/product preservation.** Weakest: forfeits the product-level matching content, because `eq:Smicro` is built from products (appH L674 hypotheses clause). It weakens the assumption into something the action no longer consumes. Not recommended, and the package agrees.
6. **R4 — restriction to the ungauged sector `A = 0`.** A scope reduction, not a relaxation, and rule 3 forbids treating it as closure. It adds nothing new, since the ungauged dictionary is already supplied exactly on the rank-4 Weyl algebra (appH L242-250).

Exploring avenues 1-3 is not penalised; each is correctly scoped by the package, and avenue 2 is the one the package leaves most explicitly open.

## Recommended disposition

**Revise, then integrate as decision-grade text (no manuscript integration this round).** The package proposes no `chapters/` edit, so there is nothing to integrate now; the deliverable is the corrected proposal and register for the author's alpha/beta/gamma/delta decision.

Required before acceptance, all small and requiring no new physics or assumptions:
- **M1**: scope the Result 2 suppression clause to the rank-4 background; state the isotropy identity `Theta^T Theta = l^2 r^2 I` as an extra hypothesis for leg (v) only; disambiguate 319's legs from appH L674's legs.
- **m2**: three "section 4" -> "section 5".
- **m3**: "section 8" -> "the option list below".
- **m4**: correct the 302 location cites and the (Err)/(M) verdict attribution.
- **m5, m6**: optional but cheap; record the correction.

On flags: I am issuing `RESEARCHER-DECISION`, not `AUTHOR-DECISION`. Under the current vocabulary `AUTHOR-DECISION` is reserved for status, priority or completion-label changes paired with `LABEL-CHANGE-PROPOSED`, and this package proposes none — "Status-label recommendation: None". The open items are the corrections above plus the alpha/beta/gamma/delta direction choice, which is a NAMCG direction choice, not a label change. The author still owns that choice and still merges; the review records the package's recommendation (delta + gamma, hold alpha, do not authorise beta alone), and I note that no A-303-1 revisit trigger fires from this package because it finds no vacuum-frame/Theta-bar coupling and holds alpha. If the author subsequently wants route (a) kept primary via alpha, that *is* a choice among materially different designs and a `MILESTONE.md` stop condition.

I withdraw my round-1 m3 phrasing "302 contained neither" as imprecise; the originator's factual correction stands and is recorded in `proposal-r2.md` L630-636.

## Corrected snippet

No new physics and no new assumption is introduced by any of the following. The extra hypothesis in C1 and C2 is **already recorded in the manuscript** (appH L674(iii): "the recorded identity \(\Theta(v)^{\mathsf T}\Theta(v)=\ell^2(v_2^2+v_3^2)\) times the unit matrix at \(v=x\)"; appH L186: "The bivector has size \(\ell r\)") — it is only made explicit here. C3 amends my own round-1 snippet, so it supersedes the "used as supplied" note at L269 and L622-623.

**C1 — Result 2, replacing L56-58** (scopes the suppression clause; the central negation is unchanged):

```
   (H3a) or (H3b) exact or derivative-type remainder, and (H4)
   `Pf Theta != 0`, the printed left action `D_mu Phi = partial_mu Phi - i A_mu Phi` of
   `eq:Dmu-Phi` is realizable in every class where O1-O4 are supplied only where `A = 0`.
   On the rank-4 background only - where the recorded isotropy identity
   `Theta(v)^T Theta(v) = l^2 r^2` (unit matrix, appH L674(iii); "the bivector has size
   l r", appH L186) holds - the failure additionally carries no semiclassical suppression
   and survives `r >> l`. The constant-Theta Abelian class has no such radius and no such
   identity, so no suppression statement is made for it.
```

**C2 — leg (v), replacing L342-345** (states the extra hypothesis and separates the two leg lists):

```
- (v) No semiclassical suppression (rank-4 background only). The failure survives
  `r >> l`. The hypothesis is stronger than (H4): appH L674(iii) derives the identity
  `sum_k C_k^dagger C_k = l^2 r^2 sum_l A^{l dagger} A^l` from the recorded isotropy
  `Theta(v)^T Theta(v) = l^2 (v_2^2+v_3^2)` times the unit matrix at `v = x`
  (appH L182, L186: "the bivector has size l r"), which `Pf Theta != 0` does not imply;
  it then makes the Hilbert-Schmidt defect of the frame mode an integral of
  `(2 pi)^{-2}|phi|^2 A` at every `l`, independent of `r`. Legs (i)-(iv) and the
  Conclusion below need only (H1), (H2) and (H4). Note that this package's legs
  (i)-(v) are not the manuscript's list: appH L674 groups the nondegenerate locus and
  the suppression identity under its (iii) and records the rank-2 zero-defect subclass
  as its (v), cited below as appH L674(v).
```

**C3 — the (H4) bullet, replacing L296-299** (amends the gatekeeper's r1 snippet):

```
(H4) Theta is nondegenerate on the class: Pf Theta != 0 (appH L674(iii)). Without
     (H4) the nondegenerate-locus leg does not apply, and appH L674(v) records a
     zero-defect subclass (rank-2 bivectors with kernel-valued connections), so the
     negation is a nondegeneracy statement. Leg (v)'s quantitative identity needs
     in addition the background isotropy Theta(v)^T Theta(v) = l^2 r^2 I
     (appH L674(iii), L186), which (H4) does not imply; that leg is therefore
     stated for the rank-4 background only.
```

**C4 — L28, L36, L41:** replace each "section 4" with "section 5" (three occurrences; L224 and L486 are already correct).

**C5 — L417:** replace "Choosing gamma in section 8 therefore authorises nothing new" with "Choosing gamma in the option list below therefore authorises nothing new".

**C6 — L429-434, replacing the "What 302 already contained" bullet:**

```
- **What 302 already contained.** 302 named the route-(a) obligations in letters - the map
  clause (M), the kinetic-matching clause (K), (H), (W), (C), (Err) and the
  Presentation-A carrier (Phi) (302 `proposal-r2.md` Result 1, L41-45, which also records
  that (Phi) "is not listed in the audits") - with per-clause supply verdicts (Result 2,
  L46-53: (H) and (W) supplied; (Err) first correction Theta^3 with coefficient -i/24 in
  the flat Abelian class and exactly zero at every order on the rank-4 Weyl algebra; (C)
  partially, in the flat 't Hooft class only), summarised in its section 1 (L203-206) as
  "(M) exact at the constant block ...; (K) negated in class; (H), (W), (C), (Err):
  partial; (Phi): none", and with the absence statement "No integrated or newly derived
  statement in the classes read supplies (Phi)" (Negative results, L123). It also carried a
  bounded no-go for (K). Its later round (`proposal-r3.md`, accepted at M5) names (Phi) as
  the candidate mechanism for a core coupling of the vacuum frame to Theta-bar, subject to
  the shift symmetry recorded at appH L7700; that is the **origin** half of O5, which this
  package's left-action negation does not touch. **This package does not claim that 302 had
  no obligation list and no absence statement**; the r1 phrasing "302 contained neither" is
  true only of the specific artefacts below and is not used here as a blanket claim.
```

Also correct the same attribution at L633 ("302 `proposal-r2.md` Result 2" -> "302 `proposal-r2.md` Result 1 and section 1").