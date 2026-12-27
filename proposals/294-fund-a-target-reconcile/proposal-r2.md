# Proposal 294-fund-a-target-reconcile, round 2  [STRUCTURAL - author only]

Decision reconciled: D6 of package 293 (gatekeeper record P5-7, `scratch/gk293/scan-attestation-5-of-5.md` section (c)).
Mode: F (reformulation of a scope statement; no mathematics of the core is changed).
Previous review: `review-r1.md` (sha1 f0a80340dcb5f5ef0487519c32350a7e776cbee3, 15709 B): ACCEPT WITH REQUIRED REVISIONS | MILESTONE none | AUTHOR-DECISION.

## Revision summary (r1 -> r2, mapped to review findings)

| Review item | r2 action | Where |
|---|---|---|
| 1, Major (R1) | Snippet R1 applied verbatim: the H3 last sentence no longer says "Until one route is complete ... still"; it states the present relation and what each route would do | H3 |
| 2, Major (R2) | New edit **H4** (snippet R2 verbatim): appH B stationarity assembly "is the missing step of Problem~A" -> "is part of the missing step of Problem~A" | appH L4908 |
| 3, Minor (R3) | New edit **H5** (snippet R3 verbatim): "the identification demanded in the missing step below" -> "named" | appH L218 |
| 4, Minor (R4) | C1 NEW block replaced by snippet R4 verbatim; ch17 A paragraph now states route (b) as meeting the item before naming its sub-problems | C1 |
| 5, Minor (record) | The old Missing-step sentence is reclassified in this proposal as "loosely worded; misleading implicature" (not "false implication [established]"); Milestone: none | Result item 3, Step 4, Claim table, Milestone |
| 6, Optional O1 (recommended) | Applied verbatim | H2 |
| 7, Optional O2 | "for example" rewording applied verbatim; the optional G clause **included** verbatim (justification below) | H3 |
| 8, Optional O3 | Applied verbatim ("or the other critical-path chains re-derived without it") | E1 |
| 9, Optional O4 | No change (review: none required) | - |
| 10, Routed | Listed unchanged under "Routed to batched corrections"; not in this payload | - |
| Scope section | Further route-(b) ingredients and ranked avenues recorded | Remaining open step |

**Snippet errors found.** None. Two remarks, neither an error:
- O2's replacement ends a source line at "of Problem~F", leaving a short source line before "uses Assumption...". This is invisible in the PDF; it is kept byte-verbatim so that the reverse-diff check can use the review's fenced text unaltered.
- R4 (like r1's H2 and E2) paraphrases the criterion's "the chains of the other items" as "the chains of the other critical-path problems". The items of Section `sec:ch17-done` are exactly the critical-path problems, so the paraphrase is faithful. It was accepted in r1.

**G clause: included.** I checked both conditions.
- **The label exists.** `\label{sec:status-G}` occurs once, at appH L8908 (`\section{Problem G: HBEV}`). The cert compiles with 0 undefined references.
- **The content is supported.**
  - G's Missing step (appH L9012-9023) item (i) reads verbatim: "a derivation, not a retained dictionary, of the identification between a Presentation-A boundary cut and \(\partial M\) under which the cut entropy becomes the local density".
  - The clause's "requires an identification of a Presentation-A cut with \(\partial M\) without Assumption~\ref{ass:dictionary}" restates that item.
  - Neither of the two named route-(b) sub-problems supplies it. The modular identification concerns \(H_D\) of a causal diamond, not a boundary cut identified with \(\partial M\).
- **It reads cleanly after R1.**
  - The clause attaches to "to Presentation~A". The sentence reads "...do not meet the item by themselves; for example, the chain of Problem~F uses ... to Presentation~A; and the chain of Problem~G requires ... (Section~\ref{sec:status-G})."
  - R1's sentence then starts fresh: "Chapter~\ref{ch:heat-kernel} computes ...".
  - The semicolon before "and" separates two long example clauses, which is a standard construction.
- **Why include it.** It keeps H3's insufficiency evidence from being F-only. It also records in the manuscript one of the further route-(b) ingredients that the review's Scope section asks to have recorded.
- **Cost.** One more mention of `ass:dictionary` in the paragraph and +171 B (CRLF).
- **Detachable.** With O2, the clause can be dropped without affecting any other edit (see Author decision).

## Result / negative result (what is established; no overclaiming)

1. The four surfaces do not contradict one another, but they name different objects.
   - ch17 names the dictionary (Assumption `ass:dictionary`).
   - appH names a modular identification.
   - ch18 L47-48 blends the two.
   - ch06 names a third object: the algebra on nonconstant backgrounds.
2. Logical relations (unchanged from r1; re-derived by the gatekeeper in review-r1 "Logical analysis"):
   - (a) [established, text comparison] The matrix-to-modular identification is not part of the statement of `ass:dictionary`, is not sufficient for it, and is not equivalent to it.
   - (b) [established, ch17 L714-716] The ch17 item has two routes: (a) `ass:dictionary` derived; (b) the chains of the other items re-derived without it.
   - (c) [author-assigned, ## 281-note D1; ch06 L162-164] The nonconstant-background algebra (slice, momenta, state, centre) and the modular identification are Problem-A sub-problems.
     - They belong to route (b) for the chains that use the `def:rhoD` algebra.
     - [unresolved] Strict necessity for route (b) is not shown.
     - [established] They are not sufficient for route (b). Examples:
       - F: ch08 L57-59; ch17 L684-686.
       - G: appH G Missing step (i).
   - (d) [established] The nonconstant-background algebra is a prerequisite of \(H_D\) on nonconstant backgrounds (`def:rhoD`). It is not part of route (a).
3. **The old Missing-step sentence is loosely worded and carries a misleading implicature** (reclassified per review finding 5; it is **not** a false implication).
   - The sentence is appH L2656-2658: "Until that identification is a lemma, Chapter~8 computes ... still Assumption~\ref{ass:dictionary}".
   - It is literally true today.
   - Its "until ... still" construction suggests that the identification alone would end Chapter 8's dependence on the dictionary. By (c) it would not.
   - The implicature is cancellable and is not asserted. No derivation, status line or gate rests on the sentence.
   - The r1 replacement ("Until one route is complete") had the same kind of implicature for route (b). r2 replaces it with R1's present-tense statement plus what each route would do.
4. Reconciled target (unchanged): Problem A is the ch17 item.
   - Either derive `ass:dictionary` (Hilbert space, Weyl map, continuum limit, error at each order in Theta), or re-derive the other critical-path chains without it.
   - The nonconstant-background algebra and the matrix-to-modular identification are sub-problems of the second route, for the chains that use the `def:rhoD` algebra.
   - Neither derives the dictionary, and the two do not meet the item by themselves.
5. Edit set r2: 8 replacements in 3 files (appH H1-H5, ch17 C1, ch18 E1-E2). ch06 is unchanged.
   - No status, priority or completion label changes. No label or criterion changes.
   - Cert PASS: 668 pp, 0 undefined, 0 Overfull.

## Target and status

- **Problem A.** The live appH ledger reads (L16-17): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." This is unchanged. The generator checks the verbatim Status/Priority/Completion clauses PRE = POST.
- **Original target.** The ch17 criterion item (L714-716), unchanged and OPEN: "Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item."
- **Gating.** ch17 L681-686 (unchanged): "A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is."

## Source reading (what was read in full vs skimmed; digest status)

- **Digest and tree.** `make_digest.py --check` printed `DIGEST CURRENT`, which is not evidence of freshness on a dirty tree. All PRE pins were re-hashed live:

| File | sha1 | Bytes |
|---|---|---|
| appH | 915c9a1ba6dd4171393c8b89073193aaff40638f | 1655209 |
| ch06 | ab03e6b0e16d07b88fc5648bd5d64d63ccaa0611 | 26809 |
| ch17 | 3773d61aa0e509f03af413799ed68bb1f9f2ba26 | 40396 |
| ch18 | 989de164f20b5fba5d19cb40c75893e443a29a2a | 4472 |

  HEAD is `14b2e15`. The only untracked item is this proposal folder.
- **Read in full this round.**
  - `review-r1.md`, `proposal-r1.md`, `make_payload_r1.py`, `edits_src_r1.tex`, `make_payload_r1.out`, `cert-r1.log`.
  - appH L12-20 (A header, ledger), L212-220 (H5 context), L2651-2658 (A Missing step), L4900-4918 (B stationarity assembly, H4 context), L8905-8915 (G header, `sec:status-G`), L9012-9023 (G Missing step).
  - ch17 L385-404 (A paragraph).
  - ch18 L42-70.
  - `scripts/payload_kit.py` cert and API.
- **Relied on from r1 (read in full in r1, pins unchanged):** ch03 L330-380, ch06 L80-260, ch08 L50-64 and L270-318, ch17 L660-740, appB L100-120.
- **Full scan.** Not performed by me. Rule 3(c) applies. The gatekeeper's r1 full scan (30/30 pins) is at the same PRE hashes. Because H4 and H5 touch new passages, the gatekeeper owes a fresh scan or a re-attested one.
- **Statement of reading.** Digest plus targeted reads.

## Core-aspect register delta

Same as r1, with two passages added (both edited only to remove integration-created staleness):

| Aspect | file:line | States | Change |
|---|---|---|---|
| B stationarity assembly | appH L4907-4908 | "the identification of \(H_D\) with the matrix algebra is the missing step of Problem~A" | H4: "is part of the missing step" |
| General-symbol dictionary paragraph closer | appH L218 | "the identification demanded in the missing step below" | H5: "named" |
| G Missing step (i) | appH L9013-9016 | cut-to-\(\partial M\) identification by derivation, not a retained dictionary | none; cited from H3 (O2 G clause) |
| ch17 criterion item A | ch17 L714-716 | routes (a)/(b) | **unchanged** (bytes from `\label{sec:ch17-done}` to EOF are identical; generator check with control) |

Other rows (`ass:dictionary`, `def:rhoD`, ch06 nonconstant algebra, `ass:emergent-op`, the appH A title/ledger/Missing step, the ch18 list entries): see r1. Their emergence classification is unchanged.

## Research and reasoning

Steps 1-3 and 5 of r1 stand as written. The gatekeeper re-derived them as items 1-4 of "Logical analysis". Changes in r2:

**Step 4 (revised): the old sentence.**
- The old sentence "Until that identification is a lemma, Chapter~8 ... is still Assumption~\ref{ass:dictionary}" is loosely worded. Its implicature ("the lemma ends the dependence") is misleading but cancellable.
- The r1 replacement "Until one route is complete" kept the same structure. Completing route (b) re-derives the *other* chains without the dictionary, but it need not change Chapter 8's relation to Chapter 3; only route (a) does that by construction.
- R1 states the present relation ("is Assumption~\ref{ass:dictionary}") and what each route would do. It contains no "until ... still" construction.

**Step 6: integration-created staleness (new; review items 2-3).**
- Once H3 is in place, A's Missing step reads "Either route ...".
- **appH L4908.** "the identification of \(H_D\) with the matrix algebra is the missing step of Problem~A" would then name one route-(b) sub-problem as the whole missing step. H4 inserts "part of".
  - The rest of that paragraph ("the assembly is localised to the modular identification of Problem~A and the map of Problem~F") stays correct. It localises the B assembly and makes no claim about A's whole missing step.
- **appH L218.** "demanded" asserts a necessity that H3 deliberately avoids. H5 uses "named".

**Step 7: insufficiency evidence broadened (O2).**
- "for example" marks F as one instance, not the only one.
- The G clause adds the second instance, from appH G Missing step (i).
- The two other ingredients of the review's Scope list are not put into the manuscript, to keep the change minimal: the region/diamond identification resting on `ass:emergent-op`, and B's regions off the Poisson-limit chart. They are recorded under Remaining open step.

**Literature.** None used. No citation is added.

## Claim classification

| Claim | Class |
|---|---|
| The modular identification is not part of the statement of `ass:dictionary` and is not in ch17's route-(a) specification | established (text comparison) |
| The modular identification is not sufficient for `ass:dictionary` | established (content) |
| The ch17 item has two routes | established (ch17 L714-716 verbatim) |
| The algebra/centre/modular sub-problems belong to Problem A | author decision (## 281-note D1) plus ch06 L162-164 |
| They lie on route (b) for the chains that use the `def:rhoD` algebra | reconciliation reading; consistent with ch17 L130-138 and ch12 |
| They are necessary for route (b) | unresolved; not asserted |
| They are not sufficient for route (b) (F chain; G Missing step (i)) | established (ch08 L57-59, ch17 L684-686, appH L9013-9016) |
| The nonconstant algebra is a prerequisite of \(H_D\) on nonconstant backgrounds | established (`def:rhoD`) |
| The old Missing step's last sentence | **loosely worded; misleading implicature** (literally true; not load-bearing) |

## Structural impact and compatibility ledger

| Commitment (from current text) | Effect |
|---|---|
| Metric emergent (ch03 L81-85; ch06 L90-94; the condensate phase of `ass:dictionary`) | preserved by derivation. No edit introduces a metric or background. H3 keeps "before the composite metric is defined". |
| ch17 full-GR matrix-derived criterion | unchanged byte for byte from `\label{sec:ch17-done}` to EOF (5139 B, sha1 1c0a5f58297791b2cfc274dac8973265572f6dfa; control FIRED) |
| ch17 gating L681-686 | unchanged. C1 (R4) is consistent with it. |
| Lorentzian GR recovery (ch17/ch18) | untouched |
| `ass:emergent-op` assigned to Problem F (ch08 L313-314) | unchanged; recorded as a route-(b) cross-dependency |
| B stationarity localisation (appH L4900-4917) | preserved. H4 only scopes "missing step" to "part of". |
| Status/priority/completion labels | unchanged. Token counts and verbatim clauses are identical PRE/POST in every file (controls FIRED). |
| `\label` multisets | unchanged in all four files (control FIRED) |

- **New obligations.** None mathematical.
- **Downstream.**
  - No `\ref` breaks (cert: 0 undefined).
  - The ToC entry and running heads for `sec:status-A` change text (probe "Problem A: infrared dictionary": 54).
  - Ledger entries that quote "matrix-to-modular map" are historical and are not edited.
  - No phenomenology chapter is affected.

## Proposed changes (exact OLD -> NEW; each OLD occurs exactly once in PRE)

LF is shown; the generator converts to CRLF. Source: `edits_src_r2.tex` (sha1 22ce67daf05ad9bc77243ca403f373ccb666dbb4, 4516 B).

**H1 - appH L12 (unchanged from r1)**
```latex
\section{Problem A: matrix-to-modular map}
```
->
```latex
\section{Problem A: infrared dictionary}
```

**H2 - appH L17-18 (r1 + O1)**
```latex
Completion: PROGRAMME CONDITIONAL. The general matrix-to-modular map
remains unproved.
```
->
```latex
Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item
of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}
derived, or the chains of the other critical-path problems re-derived
without invoking it. Neither is achieved; the general
matrix-to-modular map, a sub-problem of the second for the chains
that use the algebra of Definition~\ref{def:rhoD}, remains unproved.
```

**H3 - appH Missing step L2652-2658 (r1 + R1 + O2 incl. G clause)**
```latex
An error-controlled identification of the algebraic inclusion generated
by \(K_0\) (or of \([\hat X,\Phi]\)) with the modular Hamiltonian \(H_D\)
of a causal diamond, or with the mutual-information functional
\(U_{\mathrm{ent}}[I(A:B)]\), that holds for the general (non-quadratic)
matrix model before the composite metric is defined. Until that
identification is a lemma, Chapter~8 computes a heat kernel in a theory
whose relation to Chapter~3 is still Assumption~\ref{ass:dictionary}.
```
->
```latex
Either route of the Problem~A item of Section~\ref{sec:ch17-done}:
(a)~a derivation of Assumption~\ref{ass:dictionary} from the matrix
model that specifies the Hilbert space, the Weyl map, the continuum
limit and the error at each order in \(\Theta\); or (b)~a
re-derivation of the chains of the other critical-path problems
without Assumption~\ref{ass:dictionary}. For the chains that use the
Presentation-A algebra of Definition~\ref{def:rhoD}, route~(b)
includes two sub-problems: constructing that algebra on nonconstant
backgrounds, with its slice, canonical momenta, state and centre; and
an error-controlled identification of the algebraic inclusion generated
by \(K_0\) (or of \([\hat X,\Phi]\)) with the modular Hamiltonian \(H_D\)
of a causal diamond, or with the mutual-information functional
\(U_{\mathrm{ent}}[I(A:B)]\), that holds for the general (non-quadratic)
matrix model before the composite metric is defined. Neither
sub-problem is part of the statement of Assumption~\ref{ass:dictionary},
and the two do not meet the item by themselves; for example, the chain
of Problem~F
uses Assumption~\ref{ass:dictionary} to attribute the heat kernel of
Chapter~\ref{ch:heat-kernel} to Presentation~A; and the chain of
Problem~G requires an identification of a Presentation-A cut with
\(\partial M\) without Assumption~\ref{ass:dictionary}
(Section~\ref{sec:status-G}).
Chapter~\ref{ch:heat-kernel} computes a heat kernel in a theory whose
relation to Chapter~\ref{ch:matrix-action} is
Assumption~\ref{ass:dictionary}; route~(a) would derive that relation,
and route~(b) would re-derive the chains of the other critical-path
problems without it.
```

**H4 - appH L4908 (new; R2 verbatim)**
```latex
the matrix algebra is the missing step of Problem~A.
```
->
```latex
the matrix algebra is part of the missing step of Problem~A.
```

**H5 - appH L218 (new; R3 verbatim)**
```latex
the identification demanded in the missing step below
```
->
```latex
the identification named in the missing step below
```

**C1 - ch17 L401-402 (NEW = R4 verbatim; the criterion L714-716 is not touched)**
```latex
Hilbert space, Weyl map, continuum limit, and error at each order in
\(\Theta\).
```
->
```latex
Hilbert space, Weyl map, continuum limit, and error at each order in
\(\Theta\). The item of Section~\ref{sec:ch17-done} is also met if the
chains of the other critical-path problems are re-derived without
Assumption~\ref{ass:dictionary}. For the chains that use the
Presentation-A algebra of Definition~\ref{def:rhoD}, this includes
constructing that algebra on nonconstant backgrounds and identifying
its modular Hamiltonian from matrix data
(Section~\ref{sec:status-A}); neither step derives
Assumption~\ref{ass:dictionary}.
```

**E1 - ch18 L47-48 (r1 + O3)**
```latex
  \item the dictionary map into the modular Hamiltonian
        (Problem~A);
```
->
```latex
  \item the infrared dictionary derived from the matrix model, or the
        other critical-path chains re-derived without it (Problem~A);
```

**E2 - ch18 L66-67 (unchanged from r1)**
```latex
  \item Problem~A: the dictionary of Assumption~\ref{ass:dictionary}
        derived from the microscopic definition;
```
->
```latex
  \item Problem~A: the dictionary of Assumption~\ref{ass:dictionary}
        derived from the microscopic definition, or the chains of the
        other critical-path problems re-derived without it;
```

- **Kept.** ch06 (untouched). The ch17 criterion, the gating paragraph, the A paragraph title and `eq:dict-again`. `sec:status-A` and every label.
- **Retired.**
  - The heading "matrix-to-modular map".
  - The sentence "Until that identification is a lemma ...".
  - "is the missing step of Problem~A" (L4908).
  - "demanded" (L218).
- **Right margin.** The only new inline math is \(\partial M\), which is short. The cert reports 0 Overfull boxes.

**PRE -> POST (generator, re-computed independently by slicing in the same script; byte-equal to the spliced copies).**

| File | PRE sha1 / bytes | POST sha1 / bytes | Delta |
|---|---|---|---|
| appH | 915c9a1ba6dd4171393c8b89073193aaff40638f / 1655209 | c851444e9f6998acf16374447aeef9613ace8b32 / 1656708 | +1499 (H1 -2, H2 +308, H3 +1188, H4 +8, H5 -3) |
| ch17 | 3773d61aa0e509f03af413799ed68bb1f9f2ba26 / 40396 | 6da033e1db39ac3b0a5363af4c6d7b52ae972359 / 40850 | +454 (C1) |
| ch18 | 989de164f20b5fba5d19cb40c75893e443a29a2a / 4472 | c50795eceeb5de216237a9ab6422ca5a935f4556 / 4617 | +145 (E1 +63, E2 +82) |
| ch06 | ab03e6b0e16d07b88fc5648bd5d64d63ccaa0611 / 26809 | unchanged | - |

Spliced copies: `appH-microscopic-proofs-spliced-r2.tex`, `ch17-agenda-spliced-r2.tex`, `ch18-epilogue-spliced-r2.tex` (this folder).

## Verification scripts

- **`make_payload_r2.py`** (sha1 33ec124a344ca4c275a7b454a8edc387fc729961, 12075 B; run from the repo root; output `make_payload_r2.out`).
  1. **Reverse diff.**
     - It pins `edits_src_r1.tex` (9cab634a...) and `review-r1.md` (f0a80340...).
     - It extracts the 11 fenced latex snippets from the review byte-verbatim. The inline O2-G and O3 snippets must occur verbatim in the review; their wrapped source forms are compared modulo whitespace.
     - It applies R1, O2-G, O2, O1, R4, O3, R2/H4 and R3/H5 to the r1 blocks and asserts byte equality with `edits_src_r2.tex`. The serializer round-trips r1.
     - Control: dropping any one of the 8 edits breaks equality. All 8 FIRED. (Dropping R1 makes O2-G inapplicable; that is counted as a failure to reproduce.)
  2. **Payload checks.** It pins the 4 PRE files. For every block it runs backslash survival with a control that FIRED; H2-OLD, H4 and H5 contain no control sequence, so their control is N/A, as stated. It runs the payload_kit guards with all controls plus a hard-coded-chapter guard with a control, and checks per-edit status-token invariance. `replace_once` asserts OLD count 1. POST is recomputed independently by slicing and asserted equal.
  3. **File invariants**, each with a positive control that FIRED:
     - status-token counts (OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL, Status:, Priority:, Completion:, CRITICAL PATH, DERIVED, OPTIONAL);
     - the verbatim `Status|Priority|Completion: ... .` clause list (appH 33 clauses);
     - `\label` multisets (Counter; the control duplicates an existing label);
     - ch17 bytes from `\label{sec:ch17-done}` to EOF;
     - ch06 unchanged; retired phrasings absent; no bare LF in any POST.
- **`cert-r2.log`**: `python scripts/payload_kit.py cert <scratchpad>/cert294r2` with the three spliced files. The scratch directory is outside the repo.
  - pdflatex; bibtex; pdflatex; pdflatex: rc [0,0,0,0].
  - 0 undefined citations, 0 undefined references, 0 multiply defined.
  - Overfull hbox total 0, >2pt 0.
  - 668 pages.
  - Probes, each 1 unless stated: "Problem A: infrared dictionary" 54, "is also met if the chains", "would derive that relation", "the identification named in the missing step below", "part of the missing step of Problem A", "requires an identification of a", "for example, the chain".
  - Throwaway-repo `git diff --check` rc 0; trailing-space control FIRED.
  - Scratch trees removed. **CERT PASS.**
- **Limits.** These are mechanical checks. They do not verify the logical analysis.

## Decisions Taken (routine only)

- The O2 G clause is included. Its label is verified and it reads cleanly (see Revision summary).
- The review's snippets are applied byte-verbatim. The short source line "of Problem~F" is kept for that reason.
- Edits are ordered H1-H5, C1, E1, E2 in the source. The replacements are disjoint, so the order does not affect POST.

## Milestone assessment

**None.** This follows the gatekeeper's ruling in review-r1.
- It is not M3: the old sentence is loosely worded, with a misleading but cancellable implicature, and is not load-bearing.
- It is not M5 in substance: the package restates the target to match the unchanged criterion, changes no definition or assumption, and makes no dependency optional.
- The package remains STRUCTURAL - author only, because the author asked to approve the exact D6 text.

## Status-label recommendation

None. Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. The critical-path set is unchanged.

## Author decision needed

- **D6-a (main).** Adopt the reconciled target with the full edit set **H1, H2, H3, H4, H5, C1, E1, E2**.
  - Recommended: **yes**. It is the smallest set under which all four surfaces name the ch17 item as the target, agree where the modular and algebra sub-problems sit, and leave no appH passage stale.
  - **Core (not detachable from one another):** H2 (minus O1), H3 (minus O2), H4, H5, C1, E1 (minus O3) and E2.
    - H4 and H5 exist only because H3 changes A's Missing step. Adopting H3 without them would leave stale text.
  - **Detachable:**
    - **H1 (the rename, formerly D6-b).** H2-H5 do not depend on it. Recommended: rename, otherwise the ToC keeps naming a sub-problem as the problem.
    - **O1** (in H2): revert to r1's "a sub-problem of the second, remains unproved."
    - **O2** (in H3): revert to ": the chain of Problem~F". The G clause can be dropped separately, keeping "for example".
    - **O3** (in E1): drop "other".
    - Each detached item needs a payload regeneration and a re-cert. The generator's reverse-diff list makes this mechanical.
  - **Fallback if ch17 must stay untouched:** drop C1. The cost: ch17's A paragraph then states only route (a), and surfaces 1 and 4 agree only via appH.
- **D6-c (outside this payload): deferred to the batched corrections.** It would harmonise ch06 L247-249 and appB L113-115 with route (b), by narrowing to "its branched-cover path integral" (P5-F2).

## Routed to batched corrections (pre-existing; NOT in this payload; listed unchanged from review-r1 item 10)

- P1-F1: appH L399, dangling "named non-existence input".
- P1-F3: appH L893, status shortened (missing "for the matrix-derived label").
- P2-F3: appH L2691/L2764, hard-coded "Chapter~5".
- P3-F2: appH L5402, loose three-way attribution.
- P4-F2: appH L9645-9648, dangling "label-identification question".
- P5-F2 / D6-c: ch06 L247-249 and appB L113-115 (narrow to "its branched-cover path integral").
- P5-F3: ch17 L127-128, "after Problem~A" reads as circular under route (b).
- P5-F6: ch06 L67-68, "Appendix~\ref{sec:status-A}--…".
- ch17 L392: hard-coded "Chapter~8".

## Remaining open step

Problem A is unchanged in substance. It needs one of two routes.

**Route (a).** `ass:dictionary` derived with Hilbert space, Weyl map, continuum limit and per-order error, beyond the flat Abelian class of appH L90-.

**Route (b).** Every other critical-path chain re-derived without the dictionary. Its recorded ingredients (review-r1, Scope section) are:
1. the nonconstant-background algebra (slice, momenta, state, centre), for the chains that use `def:rhoD`;
2. the error-controlled matrix-to-modular identification, for the same chains;
3. a dictionary-free diamond/region identification. This currently rests on `ass:emergent-op` (ch06 L170-172), whose discharge is assigned to Problem F;
4. G's dictionary-free identification of the cut with \(\partial M\) (appH G Missing step (i));
5. B's regions taken off the Poisson-limit chart;
6. a matrix-side attribution of the Chapter 8 operator (F).

Strict necessity of items 1-2 for route (b) is unresolved. It depends on the final B and G chains.

**Avenues, ranked (review-r1 Scope section):**
1. Route (b) for B on the constant block with state variations only. This tests whether the nonconstant-background algebra is avoidable.
2. Route (b) region/diamond identification without `ass:emergent-op`. This is shared by B and G.
3. Route (a) beyond the flat Abelian class, through the recorded exits of the kinetic-sign no-go (appH L9785-9786): complex self-dual Theta, the K-cone as the kinetic structure, transfers with inserted background tensors.

## Special instructions for the gatekeeper

- **Rule 3(c) is triggered: a full scan of every current `chapters/**/*.tex` file is mandatory.** The PRE hashes equal the r1 scan pins, so a re-attestation against `scratch/gk294/manifest-sha1.txt` is acceptable if every pin re-hashes. H4 (appH L4908) and H5 (appH L218) are newly edited passages and need targeted re-reads in context.
- **Re-run:**
  - `make_payload_r2.py`: expect GENERATOR OK and the POSTs above.
  - The cert: expect CERT PASS.
  - Your independent POST script, extracting the OLD/NEW blocks from this proposal.
- **Re-verify:**
  - R1-R4 applied verbatim and O1/O2/O3 as stated (the reverse diff does this mechanically against review-r1.md);
  - the G clause against appH L9013-9016;
  - that H4's "part of" leaves the rest of the B assembly paragraph correct;
  - each earlier finding.
- **Must not be asserted:**
  - that any step of A is derived;
  - that the modular identification or the algebra is necessary for route (b);
  - that C1 changes the criterion;
  - that the package closes or narrows Problem A (rule 3);
  - that the old Missing-step sentence was false (it is loosely worded, with a misleading implicature).
