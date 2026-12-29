VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/0

## Verdict

The package is sound as mathematics and as recording — every load-bearing clause traces to a passage already in the tree, the two tightened clauses are faithful, the isotropy identity is exactly right (I re-derived it), no overclaim survives against 319's do-not-claim list, and Problem A is left OPEN — but three source-wording drifts sit in the nondegeneracy clause that this round specifically tightened, and the smallest accurate record restores the source's pointwise `\(A(x)=0\)`; the fix is mechanical and adds no physics.

## Source reading

**Digest + targeted reads. This is NOT a full scan.** `scratch/digest.md` read in full (417 lines, 34272 bytes; head `1e9535e1b8cada86ef98f6ec256423b58c3ff261`, tree-hash `c6f602b27b902a71`, chapters-hash `cc557dc5bfff7f1a`, 30 files, `dirty-chapters: yes`). I did not read every file in the manifest, so I do not claim one. The protocol-3(c) full-scan debt for a STRUCTURAL package is therefore **UNDISCHARGED**; `reports/ledger.md` L9913 already re-pins it to ordinal 230 and it should be repaid at that integration, not silently dropped.

Passages read **in full**:

- `chapters/appH-microscopic-proofs.tex`: L10–25 (Problem A ledger label), L120–179, L178–195, L196–255 (rank-4 stationary point, Ω, Weyl family, continuum limit, non-selection clauses), L655–680 (the "Incompatibility locus" paragraph, legs (i)–(v) and its hypothesis class), L3505–3555 (Missing step. paragraph and the Problem B header), L8148–8182 (the "One-loop and scheme-level constraints" and "A commutator-type lift" paragraphs), L10668–10685 (the "Kinetic-sign content of Assumption" paragraph).
- `chapters/ch03-matrix-action.tex`: L142–191 (`eq:Smatrix`, the weight-orientation clause, `S_matter`, L186 "The existence of such a map is enough for now"), L275–315 (`ass:frame-lock`, Presentation-B by-hand structure), L350–383 (`sec:ch3-relate`, `ass:dictionary` in full including the kinetic-sign clause L374–378 and the quadratic-transfer-class no-go L378).
- `chapters/ch17-agenda.tex`: L385–420 (Problem A item), L710–770 (`sec:ch17-done` in full).
- `MILESTONE.md` in full; `reports/ledger.md` L9751–9763 and L9885–9918; `proposals/319-route-a-assumption-dictionary/proposal-r5.md` L30–99, L120–133, L290–478, L584–618, L655–709, L845–894, L980–1003 (sha256 `d6e107758a38bb9322defd3d495c0ef595623e236e74e2521690aae86b01c36d` confirmed).
- `proposals/320-.../proposal-r1.md` (465 lines) and `payload_320.tex` (6491 bytes) in full.

No file was unreadable. Per the author directive, I reviewed against the working tree, not `HEAD`; `chapters/appH-microscopic-proofs.tex` is dirty and expected.

## Claim under review

The package originates **one recording paragraph** (`payload_320.tex`, 2 content lines plus the required trailing blank CRLF) that records, in the problem-ledger appendix: (a) the decomposition of route (a)'s missing step into five named supplies plus the kinetic-sign content of `ass:dictionary`; (b) per-supply corpus verdicts for the two named classes; (c) the bounded obstruction to the Presentation-A carrier at the rank-4 background under (H1)–(H4), with the constant-Θ Abelian record kept as a separate incompatibility rather than an instance of the same theorem; (d) the corpus-absence status of the origin half; and one closing scoped status sentence.

**Original target (unchanged).** Problem A, problem-ledger appendix, `chapters/appH-microscopic-proofs.tex` L16–17, verbatim:

> "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

Current completion criterion, `chapters/ch17-agenda.tex` `sec:ch17-done` L713–752, item 1, verbatim:

> "Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item."

The eight items listed there are A, B, C, D1, E, F, G-derived, N — this matches the dispatch snapshot. The package claims no definition, assumption, scope, status, priority or completion-label change, and I found none in the payload.

## Checks performed

Directly verified (not taken on the proposal's word):

1. **Reproduction pack.** `python -I check_320.py` re-run: **TOTAL FAILURES: 0**, exit 0, 50/50 PASS including both injected positive controls. `python -I scripts/payload_kit.py selftest`: **SELFTEST PASS** (23 positive controls). No `cert` step was run — no splice exists yet; the certificate is owed to the integrator.
2. **Byte pin.** `chapters/appH-microscopic-proofs.tex`: 1797401 bytes, sha256 `5be30a0035bd9fbe4273b8cfdeb64edf296c691954a805bcd52b66d70e221a2a`, 10792 CRLF, 0 bare LF, no BOM. Matches the item-229 POST pin exactly.
3. **Anchors.** `problems without it.` occurs exactly once (line 3546); `\section{Problem B: replica Ward identity}` exactly once (line 3548); exactly one blank line between. `Missing step.` is the last of the paragraphs of the Problem A section, so insertion lands at the section end, after the Missing-step paragraph, before the Problem B header. Placement requirement met.
4. **Payload bytes.** 3 CRLF, 0 bare LF, 0 bare CR, no BOM, pure ASCII, no tab, ends with a blank CRLF line. The 6491-vs-6489 discrepancy against the markdown fenced block is exactly the required trailing blank CRLF that `make_payload_320.py` adds (`payload.startswith(block_as_LF)` is True); this is correct, not a defect.
5. **Labels.** All 8 referenced labels (`ass:dictionary`, `ass:frame-lock`, `ch:matrix-action`, `eq:Dmu-Phi`, `eq:Smatrix`, `eq:Smicro`, `eq:dict-again`, `eq:gauge-eom`) are defined exactly once across `chapters/*.tex`; 602 labels tree-wide, zero duplicates. The payload defines no label.
6. **Independent re-derivation of the isotropy identity** (load-bearing for the no-suppression clause). From `[E₀,E₂]=E₂, [E₀,E₃]=E₃, [E₁,E₂]=E₃, [E₁,E₃]=−E₂` and `Θ(v)_{kl}=ℓ c_{kl}{}^m v_m`, the four columns are `(0,0,−ℓv₂,−ℓv₃)`, `(0,0,−ℓv₃,ℓv₂)`, `(ℓv₂,ℓv₃,0,0)`, `(ℓv₃,−ℓv₂,0,0)`; every diagonal of `Θ(v)^{\mathsf T}Θ(v)` is `ℓ²(v₂²+v₃²)` and every off-diagonal vanishes, so the identity holds **exactly for all v ∈ ℝ⁴**, not merely on Ω. Pfaffian: `Pf Θ = Θ₀₁Θ₂₃ − Θ₀₂Θ₁₃ + Θ₀₃Θ₁₂ = 0 − (ℓx₂)(−ℓx₂) + (ℓx₃)(ℓx₃) = ℓ²(x₂²+x₃²) = ℓ²r²`. At `v=x` on Ω this is `ℓ²r²·𝟙`, so the payload's "which at \(v=x\) on \(\Omega\) equals \(\ell^2r^2\) times the unit matrix" is exactly right, and `Ω` is confirmed open with `r²=x₂²+x₃²>0` at appH L182.
7. **No-overclaiming scan.** Zero occurrences in the payload of `Status:`, `Priority:`, `Completion:`, `CRITICAL PATH`, `PROGRAMME`, `as proposed`, `the researcher`, `proposal`, `319`, `320`, `cite`, `dead`, `discharg`, `inconsisten`, `appH`, `ch03`, `line `. The single `closed` hit is inside "closedness"; the single `label` hit is inside "matrix labels". The payload explicitly states "None of these records closes route~(a) or any part of the missing step" and "Problem~A remains OPEN", and explicitly states "the two records are not one theorem" — satisfying 319's constraints (g) and (h). The no-suppression clause is scoped to the rank-4 background with "no suppression statement is made for the constant-\(\Theta\) Abelian class", satisfying (i).
8. **Duplication / contradiction greps.** `Supply verdicts`, `bounded obstruction to the Presentation-A carrier`, `five named supplies`, `corpus-absence`, `derivation of unattainability`: 0 occurrences in appH. `no point of` (3), `compatible connection` (1), `has never been specified` (1) in appH and `puts in by hand` (1) in ch03 all lie inside the cited source paragraphs. No stale statement is created.
9. **Right margin.** No compile was run (read-only). Baseline measurement instead: the manuscript already contains **627 inline math spans of ≥61 source characters** (maximum 176) and builds clean under the 2pt Overfull threshold, so the payload's longest span (61 chars, `\Theta(v)^{\mathsf T}\Theta(v)=\ell^2(v_2^2+v_3^2)\,\mathbb 1`) is well inside the established baseline. The spliced-file pdflatex certificate and the `build_check.py` overfull scan remain owed to the integrator.
10. **Citations.** The payload introduces no BibTeX entry and no `\cite`; `citecheck.py` is not applicable.
11. **Internal-pointer audit of proposal-r1.md.** Every internal citation spot-checked resolves: 319 r5 L63–81, L86–92, L94–102, L124–127, L298, L310–347, L355–387, L406–439, L441–458, L586–614, L845–884, L988–1001; appH L126–143, L143, L162–168, L170, L176, L186, L194, L228, L250, L674(iii), L674(iv), L674(v), L8157–8166, L8168–8169, L10673–10674; ch03 L280–287, L301–305, L353–357, L374–378; ledger L9751–9763, L9897, L9913. Line counts confirmed (319 r5 = 1003 lines, digest = 417). No line-number cite enters the payload.

Not verified: the compile/right-margin certificate (item 9); the integrator's splice (does not exist yet).

## Findings

**Blocking: none. Major: none.**

**F1 — minor (required correction). Nondegeneracy clause drops the source's pointwise argument.**
Location: `payload_320.tex` line 2, two places.
Finding: the payload writes "\(C_k=0\) forces \(A=0\)" and "it is realizable only where \(A=0\)". The source it records, appH L674(iii), reads verbatim: "so \(\Theta^{\sharp}_x\) is invertible and \(C_k=0\) forces \(A(x)=0\)". The payload's own same sentence restores the argument ("can hold at \(x\) only where \(A(x)=0\)"), so the two readings sit side by side.
Reason: `C_k=\Theta_{kl}A^l` is defined pointwise, so the source's `A(x)=0` is the pointwise locus and is the *safer* form; `A=0` unqualified reads as a global field equation. The originator's stated motivation for the change — not asserting `A=0` on all of Ω — is already satisfied by the source's own form, so the deviation buys nothing and is the one clause this round was tightened around.
Required action: restore the argument `x` in both occurrences (snippet below).

**F2 — minor (researcher's choice). The kinetic-sign verdict compresses two source qualifiers.**
Location: line 2, "records as not derivable within the real quadratic transfer class and as a datum".
Finding: appH L10674 reads "not derivable within this transfer class **on real data** and is a datum, **free in sign for every class member**"; ch03 L378 reads "for real non-degenerate \(\Theta^{\mu\nu}\) … **on these data** the sign of the kinetic term is an independent datum". The payload folds "real" into the class name and drops "on real data" and the sign-freedom content.
Reason: the compression is defensible — the reality restriction survives, and ch03 L378 supports "on these data" — and it is an omission, not an overclaim. But `check_320.py` verifies the *source* phrase (with "on real dat") and not the payload's rendering, so the pack does not catch this class of drift.
Required action: none mandatory. If the originator wants the strictest faithfulness, restore "on these data" and add "free in sign for every class member".

**F3 — minor (researcher's choice). The formality clause narrows its source.**
Location: line 2, "a general natural correction at order \(\Theta^2\) is recorded as supplied by formality".
Finding: appH L170 records the formality correction as all-orders; the order-\(\Theta^2\) restriction is the context (the Θ² associator), not a property of the source clause.
Reason: context disambiguates, so this is not false, but the narrowing is not in the tree.
Required action: none mandatory. Optional: "a correction at order \(\Theta^2\) of the same formality type".

**F4 — minor (researcher's choice). Two clarifiers are traceable to 319, not to the tree.**
Location: line 2, "an identity that \(\operatorname{Pf}\Theta\ne0\) does not imply" and "with Euclidean sums over the matrix labels".
Finding: neither appears in a manuscript passage; both come from 319 r5's do-not-claim list (L988–1001).
Reason: I verified the first independently and it is true — the map `v ↦ Θ(v)` has image at most 4-dimensional inside the 6-dimensional space of antisymmetric 4×4 matrices, so a generic invertible Θ is outside it and `\(\operatorname{Pf}\Theta\ne0\)` cannot imply the isotropy identity. The second matches appH L674(iii)'s `\(\sum_l \operatorname{tr}(A^{l\dagger}A^l)\)`. Neither violates rule 7 (no numbers involved). Both prevent specific misreadings.
Required action: none. I recommend keeping both; the proposal should simply record that they are 319-derived clarifiers rather than tree-sourced clauses.

**F5 — informational. Chart-scoping of the isotropy identity is a narrowing, not an overclaim.**
The payload says "for every \(v\) in the chart \(x\)"; appH L228 says "for every \(v\)" under the preamble "In the chart \(x\) the bivector is linear". My re-derivation (item 6) shows the identity holds for all `v ∈ ℝ⁴`. The narrower statement is true and safe. Flagged only so the integrator does not "correct" it toward the stronger form without re-checking.

**F6 — minor. "four hypotheses" while (H3c) is flagged in-line as a corpus fact.** Self-consistent: the count refers to the labels (H1)–(H4), and the parenthetical marks the third case out. No action.

**F7 — minor (optional strengthening). 319's "not excluded" list is only partially reproduced.**
319 r5 L599–600 names two escapes the payload does not name explicitly: non-unital / non-product-preserving realizations (outside (H1)) and the multiplication-carrying remainder (outside (H3a)/(H3b)). The degenerate-Θ subclass and the specified matter sector *are* named; the other two appear only inside the hypothesis statements as "admitted only in the recorded form" / "being unspecified". The closing disclaimer subsumes them, so this is an omission, not an overclaim.

**F8 — procedural.** No compile and no splice certificate exist yet. Owed to the integrator at ordinal 230, together with the protocol-3(c) full scan (ledger L9913).

## Scope of what is established

**Proved / DERIVED, within the payload's exact hypotheses.** Under (H1) unital product-exact symbol map, (H2) product-level consumption on the slowly varying matrix-valued class of `eq:Smicro`/`eq:gauge-eom` with the unit in that class, (H3a) exact commutator identity or (H3b) derivative-type remainder, and (H4) `\(\operatorname{Pf}\Theta\ne0\)`, the left-action half of route (a) is unattainable except pointwise where `\(A(x)=0\)`. This is a synthesis of integrated results (appH L670–674, L8168–8169), independently re-derived here for the isotropy identity and the Pfaffian.

**Recorded, not proved.** The (H3c) case is a corpus-absence claim over the integrated tree at the pinned state, not a theorem and not an impossibility. The origin half (no specified `\(S_{\mathrm{matter}}\)`; no specified carrier) is a corpus fact. The per-supply verdicts for O1/O2/O4 are absence-over-corpus records.

**Conditional and still OPEN.** Problem A remains OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. Nothing here discharges `ass:dictionary`, `ass:frame-lock`, or the kinetic-sign datum. Spacetime and the metric remain emergent; the payload makes the metric's kinetic term a *matching condition* and the sign a *datum*, which is the manuscript's existing position (ch03 L377, L378).

**No closure by scope.** The payload does not name a status, priority or completion label, and its closing sentence is an explicit non-closure disclaimer. No label change is proposed, so `LABEL-CHANGE-PROPOSED` does not apply.

**Avenues that could still favour the infrared / full-GR derivation**, ranked by how much they would change the conclusion's logical form rather than its domain (these are the researcher's to pursue, not mine):

1. **A remainder that could carry a multiplication part** — the single hypothesis whose relaxation changes the form of the negation. (H3a)/(H3b) are what force `\(L_k\)` to be a derivation; appH L8164 closes this door only for the *recorded* star form in which every star term carries at least one derivative on each factor. A remainder outside that form is unspecified, not excluded.
2. **A specified matter sector** — the origin half carries no obstruction at all, only an absence (appH L8158). Supplying `\(S_{\mathrm{matter}}\)` or a shift-breaking lift would convert a corpus fact into content.
3. **A non-unital / non-product-preserving realization class** — bounded in value: appH L674 records that this "forfeits the product-level matching content of Assumption~\ref{ass:dictionary} because Equation~\eqref{eq:Smicro} is built from products", so it trades the obstruction against the assumption's own content.
4. **Relaxing (H4)** — the rank-2 kernel-valued subclass (appH L674(v)) has zero defect, but that delivers a *different, degenerate* failure for the printed action rather than a compatible connection, so it is the least promising of the three relaxations.
5. **Selection of the rank-4 background by the matrix integral** — this would upgrade the rank-4 leg's scope from "recorded on a background" to "derived for the selected background", but it would not change the negation's hypotheses or conclusion.

## Recommended disposition

**Revise, then integrate.** The paragraph is otherwise ready: integrate at ordinal 230, inside the Problem A section, immediately after the `Missing step.` paragraph and before `\section{Problem B: replica Ward identity}`. The only required edit is F1 (restore the `x` argument in two places). F2–F4, F7 are the researcher's discretionary choices and I have marked which I recommend. The integrator owes, at the same step: the spliced-file pdflatex certificate via `payload_kit.py cert`, a `build_check.py` run confirming no new Overfull \hbox above 2pt against the recorded baseline, CRLF/BOM preservation, and — separately — the protocol-3(c) full scan re-pinned to ordinal 230 (ledger L9913), which this review did not discharge.

No new physics and no new assumption is introduced by any correction below.

## Corrected snippet

Two substitutions inside `payload_320.tex` line 2. Extra assumptions: none. New mathematics: none.

1. In the rank-4 clause:

   from
   > `so that \(\Theta^{\sharp}\) is invertible and \(C_k=0\) forces \(A=0\):`

   to
   > `so that \(\Theta^{\sharp}\) is invertible and \(C_k=0\) forces \(A(x)=0\):`

2. In the (H1)–(H4) conclusion:

   from
   > `the left-action half is a derivation of unattainability: it is realizable only where \(A=0\),`

   to
   > `the left-action half is a derivation of unattainability: it is realizable only where \(A(x)=0\),`

Both substitutions match the verbatim source at `chapters/appH-microscopic-proofs.tex` L674(iii) and are pointwise, so they strengthen rather than weaken the record. After the edit, re-run `python -I check_320.py`; its 17 required tokens and 10 quoted-phrase uniqueness checks are unaffected by the subscript, but the payload byte length changes by 4 and the generator's shape assertions must be re-satisfied.
