VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict

All eight round-1 findings are closed — F1 applied exactly as specified, F2/F3/F7 adopted at strictest fidelity with every restored phrase verbatim from the tree, F5/F6 correctly left unchanged, F4 closed by a provenance correction that is **right and that corrects an error of mine** — the r1→r2 payload diff is exhaustive and contains only those edits, and no new blocking or major finding arises; the five new findings are all record-keeping defects in `proposal-r2.md`, none in the payload, none gating integration.

## Source reading

**Digest + targeted reads. NOT a full scan** — same mode as round 1, as directed. `python -I scripts/make_digest.py --check` prints `DIGEST CURRENT`, but per the standing caveat that is weak evidence on a permanently dirty tree; I instead re-verified `chapters/appH-microscopic-proofs.tex` by sha256 directly (unchanged since round 1), which is stronger. No file was unreadable.

Passages read in full **this round** (on top of the round-1 reads, which remain valid because appH is byte-identical):

- `chapters/appH-microscopic-proofs.tex` L166–177 (the "Order-\(\Theta^2\) coboundary dichotomy" paragraph and the pullback / chart-blindness / scalarity paragraphs) — for F3; L222–233 (the "Local constant-\(\Theta\) form of the rank-4 stationary point" paragraph) — for F4/F5; plus re-use of the round-1 full reads of L10–25, L120–195, L655–680, L3505–3555, L8148–8182, L10668–10685.
- `chapters/ch03-matrix-action.tex` L356–383 (`ass:dictionary` in full, including the quadratic-transfer-class no-go at L378) — for F2.
- `proposals/320-.../proposal-r2.md`: L1–76, L233–365, L497–615.
- `MILESTONE.md` in full (re-read for the trigger assessment).
- `reports/ledger.md` L9908–9918 plus phrase-level line-location of every ledger pin the proposal cites.

## Claim under review

Round 2 of the same single-paragraph recording package. Problem A, problem-ledger appendix, verbatim and untouched:

> "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

Current completion criterion, `chapters/ch17-agenda.tex` `sec:ch17-done` item 1, verbatim:

> "Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item."

The eight critical-path items there remain A, B, C, D1, E, F, G-derived, N. No label, priority, completion classification, definition, assumption or scope statement is touched.

## Checks performed

**Reproduction pack.** `python -I check_320r2.py` from inside the proposal folder: **TOTAL FAILURES: 0**, 76 checks. The new controls genuinely fire: brace control, environment control, and the new *"F1 assertion fires if the pointwise argument is dropped"*. The three F1 assertions are independent of my own scan (pointwise form found 3×, bare form gone, source's own restored argument survives). The four round-1 pins are asserted by **sha256, not just byte count**, and all four match my independent measurement: `proposal-r1.md` `56222c26…`, `payload_320.tex` `c471b649…`, `make_payload_320.py` `0c4aa85e…`, `check_320.py` `0a70dd36…`. `python -I scripts/payload_kit.py selftest`: **SELFTEST PASS** (23 controls).

**File hashes.** All five coordinator-supplied hashes match the files on disk: `proposal-r2.md` 56495 / `ef0380ce…`, `payload_320r2.tex` 6998 / `1ddfc766…`, `payload_320.tex` 6491 / `c471b649…`, `check_320r2.py` 14129 / `bb3d9068…`, `review-r1.md` 19292 / `dea43cdb…`. The markdown fenced block matches `payload_320r2.tex` after EOL normalisation plus the required trailing blank CRLF — the same 2-byte relationship I verified at round 1, so the convention holds.

**Diff discipline — verified exhaustively, not by sampling.** The r1→r2 body diff is **11 character-level ops grouping into exactly 5 semantic edits**, +507 bytes (6491→6998; body 6387→6894 chars, two independent measurements agreeing). Every other character is byte-identical. I then sampled **19 clauses I verified at round 1** — the five named supplies, the two-named-classes framing, the O1/O2 scope clauses, the flat-Abelian scope clause, the error-bound clause, the continuum-limit clause, the absence-not-impossibility verdict, "the two records are not one theorem", all four (H1)–(H4) statements, the separate-records clause, both conclusion types, the origin-half record, the `ass:frame-lock` unexcluded-mechanism clause, the constant-Θ incompatibility record, the no-suppression carve-out, and the closing status sentence — and **all 19 are byte-identical**. No drift in untouched clauses.

**F1 (required) — CLOSED.** Zero occurrences of bare `\(A=0\)`; three of `\(A(x)=0\)`, at exactly the two rank-4 clauses and the (H1)–(H4) conclusion. Source appH L674(iii) reads "so \(\Theta^{\sharp}_x\) is invertible and \(C_k=0\) forces \(A(x)=0\)". Match.

**F2 — CLOSED.** r2 reads "not derivable within the quadratic transfer class on real data and as a datum, free in sign for every class member." Both restored phrases are verbatim: appH L10674 "not derivable within this transfer class on real data and is a datum, free in sign for every class member"; class name from ch03 L378 "Within the quadratic transfer class the requirement sharpens to a no-go". The r1 compression is gone and the sign-freedom content is restored.

**F3 — CLOSED.** r2 reads "a natural jet-dependent correction at order \(\Theta^2\) is recorded as supplied by formality for every smooth Poisson bivector, while what remains open is its selection by the matrix theory." appH L170 verbatim: "Kontsevich's formality theorem~\cite{Kontsevich2003formality} supplies a natural jet-dependent correction for every smooth Poisson bivector, so what remains open here is not the existence of a general natural correction but its selection by the matrix theory." The r1 narrowing is removed; the order qualifier is the paragraph's own title scope. **No `\cite` added** — zero `\cite` and zero occurrences of `Kontsevich` in the payload; rule 7 respected.

**F4 — CLOSED, and my round-1 statement was wrong.** The originator's correction is right: "with Euclidean sums over the matrix labels" is verbatim appH L228 — "In the chart \(x\) the bivector is linear, and with Euclidean sums over the matrix labels \(\Theta(v)^{\mathsf T}\Theta(v)=\ell^2(v_2^2+v_3^2)\,\mathbb 1\) for every \(v\)." My r1 F4 said *neither* clarifier appears in a manuscript passage; that is false for clarifier (ii). I record this as a gatekeeper error in `review-r1.md`, **not** `PRIOR-CLAIM-ERROR`: no merged or accepted manuscript claim is wrong, and the payload was never integrated. Clarifier (i) ("an identity that \(\operatorname{Pf}\Theta\ne0\) does not imply") remains 319-derived; I re-confirmed it is mathematically true (the image of \(v\mapsto\Theta(v)\) is at most 4-dimensional inside the 6-dimensional space of antisymmetric 4×4 matrices). Keeping both is the right call.

**F5 — CLOSED, no change correct.** The same L228 read shows the source itself says "for every \(v\)" under the chart preamble, so the payload's "for every \(v\) in the chart \(x\)" is the tree's own scoping, and my round-1 re-derivation (identity holds for all \(v\in\mathbb R^4\)) means no strengthening is needed or wanted. The originator's reason for not touching it is right.

**F6 — CLOSED, no change correct.**

**F7 — CLOSED.** The new sentence names both escapes. The middle clause "forfeits the product-level matching content of Assumption~\ref{ass:dictionary} because Equation~\eqref{eq:Smicro} is built from products" is verbatim from appH L674's hypotheses-and-limits sentence. Both escape statements are correct and neither overclaims: non-unital / non-product-preserving realizations lie outside (H1) by construction; a multiplication-carrying remainder lies outside (H3)'s first two cases and is stated as "unspecified rather than excluded" — the corpus-absence framing, not a theorem. No new hypothesis is introduced.

**F8 — ACKNOWLEDGED, still owed.** No compile, no splice certificate, no protocol-3(c) full scan. Ledger L9917 (the proposal cites L9913) still reads "Protocol-3(a) full scan: UNDISCHARGED (carried from ordinal 227; last literal scan ordinal 222 / gk310), re-pinned to ordinal 230." **The debt remains owed at integration.**

**Unchanged guarantees — independently verified.** Exactly one paragraph (heading line + body line + trailing blank CRLF; no internal blank line, no display, no environment opened); the closing scoped status sentence is final and unchanged ("…and Problem~A remains OPEN."); no new mathematics (the only math change is `(x)` inside two existing spans — span count still 46, longest span unchanged at 61 chars inner / 65 with delimiters, against the 627-span baseline of ≥61 chars I measured at round 1); no new citation; no new number (numeric literals in the body are only {0,1,2,3,4}, all pre-existing); zero forbidden tokens (`Status:`, `Priority:`, `Completion:`, `CRITICAL PATH`, `PROGRAMME`, `as proposed`, `the researcher`, `proposal`, `319`, `320`, `cite`, `this package`, `dead`, `discharg`, `inconsisten`, `appH`, `ch03`, `line `); no label defined; route (a) not claimed dead, closed or discharged; "the two records are not one theorem" retained; no-suppression clause still scoped to the rank-4 background with the explicit constant-Θ carve-out; spacetime and the metric remain emergent.

**Mechanics.** appH sha256 `5be30a00…`, 1797401 bytes, 10792 CRLF, 0 bare LF, no BOM — unchanged. Anchor `problems without it.` count 1 (line 3546); `\section{Problem B: replica Ward identity}` count 1 (line 3548); exactly one whitespace line between. All 8 referenced labels defined exactly once tree-wide. `git status` shows only `chapters/appH-microscopic-proofs.tex` among manuscript files modified, unchanged from round 1.

**Not verified:** the spliced-file pdflatex certificate and the `build_check.py` overfull scan (no splice exists; integrator obligations).

## Findings

**Blocking: none. Major: none. All five new findings are in `proposal-r2.md`, not in the payload.**

**G1 — minor. Wrong byte-cost numbers in the Dispositions and Supersession records.**
Location: `proposal-r2.md` L299, L352, L361, L521.
Finding: L299 records F2 at "+39 bytes" (measured **+45**); L352 records F7 at "+429 bytes" (measured **+414**); L361 records the net as "+472 bytes" (measured **+507**, confirmed two ways: 6491→6998 file bytes and 6387→6894 body characters); L521 records "the body is 6894 characters, up 725 from round 1's 6169" — r1's body is **6387** characters and the increase is **507**, and neither 6169 nor 725 matches anything I can reproduce.
Reason: these are reported as measurements. The payload is sha256-pinned so nothing is load-bearing, but rule 7 forbids unsourced numbers and a wrong delta in the audit record is the kind of thing an integrator or a later round propagates.
Required action: correct the four numbers. **Non-gating** for integration of the payload.

**G2 — minor. Stale ledger line pins.**
Location: `proposal-r2.md` L40 ("ledger L9897"), L356 ("ledger L9913").
Finding: the ledger has grown by 4 lines since round 1; "the mathematics needs no further work" is now at **L9901** and "re-pinned to ordinal 230" at **L9917**. The earlier pins (L9751 A-302-1, L9752, L9761–9763 A-303-1) sit before the growth point and remain correct.
Reason: `reports/ledger.md` is a single-writer append-only file; line pins drift between rounds.
Required action: refresh or de-pin (quote the phrase, not the line). Non-gating.

**G3 — minor. Incomplete supersession table.**
Location: `proposal-r2.md` L515–518.
Finding: `6998_SHA`, `5878_SHA`, `14129_SHA` are left as placeholders, and `proposal-r2.md` is recorded at "56386 at the write preceding this note" whereas the delivered file is 56495 bytes / `ef0380ce…`.
Reason: the self-reference limitation is legitimate for `proposal-r2.md` itself, but the other three files are not self-referential and their hashes could have been filled in. The coordinator holds the authoritative values and all three match disk.
Required action: complete the table at the next touch. Non-gating.

**G4 — minor. Stale round-1 decision record contradicted by the Dispositions section.**
Location: `proposal-r2.md` L543 vs L280–288.
Finding: L543 still states as current "the nondegeneracy clause now reads '$C_k=0\) forces \(A=0\): …'" with the parenthetical reason that motivated the round-1 change. F1 has superseded both the wording and the reason.
Reason: a reader of `proposal-r2.md` alone finds L543 contradicted by L280–288.
Required action: mark L543 superseded by F1, or restate it in the pointwise form. Non-gating.

**G5 — trivial.** `proposal-r2.md` L610–611 uses the compressed r1 form "a datum on real quadratic transfer data", the wording F2 replaced. Proposal prose, not manuscript text. No action needed.

## Scope of what is established

**Proved / DERIVED, within the payload's exact hypotheses.** Under (H1) unital product-exact symbol map, (H2) product-level consumption on the slowly varying matrix-valued class of `eq:Smicro`/`eq:gauge-eom` with the unit in that class, (H3a) exact commutator identity or (H3b) derivative-type remainder, and (H4) \(\operatorname{Pf}\Theta\ne0\), the left-action half of route (a) is unattainable except pointwise where \(A(x)=0\). Round 2 changes no mathematics here; I re-verified the load-bearing isotropy identity and Pfaffian at round 1 (\(\Theta(v)^{\mathsf T}\Theta(v)=\ell^2(v_2^2+v_3^2)\,\mathbb 1\) for all \(v\); \(\operatorname{Pf}\Theta=\ell^2(x_2^2+x_3^2)=\ell^2r^2\)) and appH is byte-identical.

**Recorded, not proved.** The (H3c) case is a corpus-absence claim, not a theorem. The origin half is a corpus fact. The O1/O2/O4 verdicts are absence-over-corpus records.

**Conditional and still OPEN.** Problem A remains OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. Nothing here discharges `ass:dictionary`, `ass:frame-lock`, or the kinetic-sign datum. Round 2's new sentence makes the boundedness *more* explicit, not the scope wider.

**No closure by scope.** No status, priority or completion field is restated or changed; the closing sentence says only that Problem A "remains OPEN".

**Avenues that could still favour the infrared / full-GR derivation** (unchanged from round 1, and now named explicitly inside the payload itself — ranked by how much each changes the conclusion's logical form rather than its domain):

1. **A remainder that could carry a multiplication part.** Now recorded in the payload as outside (H3)'s first two cases and "unspecified rather than excluded". This is the only hypothesis whose relaxation changes the *form* of the negation: (H3a)/(H3b) are what force \(L_k\) to be a derivation. appH L8164 closes the door only for the *recorded* star form in which every star term carries at least one derivative on each factor.
2. **A specified matter sector.** The origin half carries no obstruction, only an absence (appH L8158). Supplying \(S_{\mathrm{matter}}\) or a shift-breaking lift converts a corpus fact into content.
3. **A non-unital / non-product-preserving realization class.** Now named in the payload. Bounded value: appH L674 records that this "forfeits the product-level matching content of Assumption~\ref{ass:dictionary} because Equation~\eqref{eq:Smicro} is built from products", so it trades the obstruction against the assumption's own content.
4. **Relaxing (H4).** The rank-2 kernel-valued subclass (appH L674(v)) has zero defect, but delivers a different, degenerate failure for the printed action rather than a compatible connection. Least promising.
5. **Selection of the rank-4 background by the matrix integral.** Would upgrade the rank-4 leg's scope from "recorded on a background" to "derived for the selected background"; would not change the negation's hypotheses or conclusion.

## Recommended disposition

**Integrate as-is.** `payload_320r2.tex` (sha256 `1ddfc76668c701a38cf4aa3ca626b32ac90c0dc377498c86377a619f79f4303e`, 6998 bytes) is **integration-ready for ordinal 230**. My ACCEPT covers exactly that byte string; the G1–G5 findings are defects in `proposal-r2.md`, which is not part of the manuscript, and they do not gate the splice.

**Integrator obligations at ordinal 230:**

1. Spliced-file pdflatex certificate via `python scripts/payload_kit.py cert` on the post-splice `chapters/appH-microscopic-proofs.tex` (out-of-repo compile, DEAD-control check, SHA-1 and byte count recorded against the pack).
2. `python scripts/build_check.py` — two pdflatex passes, zero undefined/multiply-defined references, and the **2pt** Overfull \hbox scan against the recorded baseline. My right-margin evidence is a proxy only: the payload adds no inline math span (count still 46, longest still 61 chars inner), and the manuscript already carries 627 spans of ≥61 source chars (max 176) building clean under 2pt.
3. CRLF-only, UTF-8-without-BOM preservation, and the canonical splice rule: insert heading + body + one blank CRLF line immediately before `\section{Problem B: replica Ward identity}` (equivalently `replace(anchor, payload + anchor)`). Re-verify both anchors and **re-pin the appH byte state at integration time** — the pins `5be30a00…` / 1797401 bytes / 10792 CRLF / 0 bare LF hold only at the current tree state, and `reports/ledger.md` has already moved under this package (G2).
4. **Protocol-3(c) full scan remains UNDISCHARGED and is owed at ordinal 230** (ledger L9917, carried from ordinal 227; last literal scan ordinal 222). This review did not discharge it: I read digest plus targeted reads and did not read every file in the manifest.
5. After the splice, refresh the digest (`make_digest.py`) before re-tasking any agent that relies on it, and record the POST pin.
6. G1–G4 above are for the originator at the next touch, or may be waived by the author; they do not block the splice.

**Author-facing notes (non-blocking, no label change proposed).** The proposal's own "Author decision needed" items 2 and 3 are research-direction and scheduling questions (whether (alpha) is ever scoped as its own package; whether the full-scan debt is discharged before the next chain starts) and neither changes a status, priority or completion label, so no `AUTHOR-DECISION` or `LABEL-CHANGE-PROPOSED` flag applies. Merging remains the author's alone.

## Corrected snippet

No snippet is needed for the payload — it integrates as written. The four G1 numbers, for the originator's record, measured independently two ways:

- `proposal-r2.md` L299: F2 cost **+45 bytes** (not +39).
- `proposal-r2.md` L352: F7 cost **+414 bytes** (not +429).
- `proposal-r2.md` L361: net **+507 bytes**, 6491 → 6998 (not +472).
- `proposal-r2.md` L521: "the body is 6894 characters, up **507** from round 1's **6387**" (not "up 725 from … 6169").

No new physics, no new assumption, no new mathematics enters any of these corrections.
