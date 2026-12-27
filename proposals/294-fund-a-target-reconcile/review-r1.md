VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: AUTHOR-DECISION | PROGRESS: first | OPEN: 0/2

## Verdict
The reconciliation is logically sound and its mechanics reproduce exactly. Four small wording revisions are still required, all within the package: two of the edits as written would leave stale statements elsewhere in the appendix, the new last sentence of H3 has the same flaw the package sets out to remove, and C1 assumes route (b) without stating it.

## Source reading
**Full scan.** The scan stands.
- I read all five attestations in full: `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk294\scan-attestation-1-of-5.md` through `-5-of-5.md`.
  - appH L1-9904 was read in four contiguous passes.
  - ch06, ch17 and ch18 were read in full.
  - 28 files are carried forward at hashes identical to the gk293 pins. Those pins are themselves full-read in gk293.
- I re-hashed all 30 entries of `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk294\manifest-sha1.txt` (SHA-1 and bytes): **30/30 OK**.
- Tree state: HEAD is `14b2e15`, and the only untracked item is `?? proposals/294-fund-a-target-reconcile/`.
- Targeted reads of my own:
  - ch03 L340-372 (`ass:dictionary`)
  - ch08 L52-62
  - ch17 L125-140, L385-404, L678-720
  - ch06 L175-190 (`def:rhoD`)
  - appH L12-20, L214-218, L4903-4917
  - ch18 L40-70
  - MILESTONE.md
- No file was unreadable.

## Claim under review
**The claim.** Problem A's target, as stated in appH, ch17 and ch18, is brought into line with the ch17 criterion item:
- route (a): Assumption `ass:dictionary` is derived; or
- route (b): the chains of the other items are re-derived without it.

The nonconstant-background algebra and the matrix-to-modular identification are placed as sub-problems that route (b) includes for the chains that use `def:rhoD`. Neither of them derives the dictionary. The edits are H1-H3 (appH), C1 (ch17) and E1/E2 (ch18).

**Problem A, live ledger, verbatim (appH L16-17):** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." The package leaves this unchanged.

**The criterion (ch17 L714-716):** "Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item."

## Checks performed

**Pack reproduction**
- `make_payload_r1.py`: rc 0. Its stdout is identical to `make_payload_r1.out` after EOL normalisation, and the spliced files are unchanged by the re-run.
- Generator checks: all backslash-survival and guard positive controls FIRED (the H2-OLD control is N/A, as stated). Every OLD occurs exactly once. Status-token counts and label sets are unchanged, both with controls. ch06 is unchanged. GENERATOR OK.
- `payload_kit.py selftest`: **SELFTEST PASS** (23 controls fired).

**Independent POST computation**
- I wrote my own script. It extracts the 12 OLD/NEW blocks from `proposal-r1.md` itself (not from `edits_src_r1.tex`), converts LF to CRLF and does a count-1 replace.

| File | Independent POST | Matches pack and spliced copy |
|---|---|---|
| appH | `e675155df7663d16f596edd9d8868aa909cc4e9e` / 1656358 | yes, byte-equal |
| ch17 | `3441e446bb6cc11a9e3ae5c13a2ef14cb3069469` / 40732 | yes, byte-equal |
| ch18 | `29377c11c14c5ae563127ce1a774b3a9694381c5` / 4611 | yes, byte-equal |

- No bare LF in any POST file.

**Invariants (my own counts, PRE equals POST in all three files)**
- Token counts: `Status:` 11/0/0, `Priority:` 11/0/0, `Completion:` 11/0/0, `CRITICAL PATH` 12/11/0, `PROGRAMME CONDITIONAL` 102/2/0, `OPEN` 26/16/0, `DERIVED` 1/7/0, `OPTIONAL` 3/5/0.
- `\label` multisets are identical.
- ch17 is byte-identical from `\label{sec:ch17-done}` to the end of the file, so the criterion is unchanged.
- **No Status/Priority/Completion token, no criterion text and no label changes.**

**Compile certificate**
- I re-ran the cert in the out-of-repo scratchpad (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\cert294gk`).
- Result: **CERT PASS**. rc [0,0,0,0], 668 pp, 0 undefined, 0 multiply defined, 0 Overfull boxes (none above 2pt), diff-check control FIRED, scratch trees removed.

**Logical analysis, re-derived**
1. **Different objects.**
   - `ass:dictionary` (ch03 L345-364) is a correspondence between the commutator `[X̂_μ,Φ]` and `iΘD^νΦ` for a slowly varying continuum field, plus a kinetic-sign matching condition.
   - The identification is a statement that a specific operator inclusion equals the modular Hamiltonian H_D (or U_ent).
   - **Not sufficient:** knowing that one generator is modular gives no field map for general Φ, no continuum limit and no kinetic matching.
   - **Not equivalent:** this follows from the previous point.
   - **"Not a sub-step"** is correctly hedged. The text claims only "not part of the statement". The proposal concedes that a proof of the dictionary might use modular data as a tool. H3's "Neither sub-problem is part of the statement of …" and C1's "neither step derives …" both say only what is established.
2. **"Includes", not "requires".** This is the right word.
   - Strict necessity of the nonconstant-background algebra for the B chain is genuinely unresolved, because B might close on the constant block with state variations only.
   - The identification is needed for B *as currently specified* (ch17 L130-138 requires the first law with eq:HD-boost and the replica area coefficient of the `def:rhoD` algebra), but not provably for every possible B chain.
   - "Includes" matches ch06 L162-164 ("part of Problem~A") and the author's ## 281-note D1.
3. **Prerequisite.** `def:rhoD` defines H_D = −ln ρ_D, with ρ_D obtained from A_D. So on nonconstant backgrounds the algebra (and its state) must exist before H_D does. **Verified.** The algebra is not part of route (a).
4. **F-chain insufficiency.** ch08 L57-59 reads verbatim: "The dictionary is needed to attribute this calculation to Presentation~A, not to formulate it in Presentation~B." The ch17 gate L684-686 also names F. Route (b) requires F to be re-derived without the dictionary, and the two sub-problems supply no matrix-side fluctuation operator. **Supported.**
   - A second, independent basis exists: `ass:emergent-op` is assigned to F (ch08 L313-314).

**Not independently verified.** Nothing. There are no citations in the package.

## Findings

**M3 ruling: not M3.**
- The old sentence ("Until that identification is a lemma, Chapter~8 computes … still Assumption~\ref{ass:dictionary}") is literally true today.
- The defect is the "until … still" implicature that the lemma would end the dependence. That implicature is cancellable and is not asserted.
- No derivation, status line or gate rests on the sentence. The ch17 L684-686 gate and appH L4914-4916 state the dependence correctly.
- This falls under MILESTONE.md's routine class: "restatements with sharper scope … non-load-bearing text". I agree with pass 2.

**MILESTONE code: none.**
- My judgement on M5: the package restates the target to match the unchanged criterion. It changes no definition or assumption and makes no dependency optional.
- `AUTHOR-DECISION` is set only because the author asked to approve the exact D6 text.

1. **Major (R1). Location:** H3, last sentence.
   - *Finding:* "Until one route is complete, Chapter~\ref{ch:heat-kernel} … is still Assumption~\ref{ass:dictionary}" carries the same kind of implicature the package removes. Completing route (b) re-derives the other chains without the dictionary, but it need not change Chapter 8's relation to Chapter 3. Only route (a) does that by construction.
   - *Reason:* The replacement is internally inconsistent with the package's own Step 4.
   - *Required action:* snippet R1.
2. **Major (R2). Location:** appH L4908, B stationarity assembly: "the identification of \(H_D\) with the matrix algebra is the missing step of Problem~A".
   - *Finding:* Once H3 is integrated, A's Missing step reads "Either route…". This sentence would then name one route-(b) sub-problem as the whole missing step.
   - *Reason:* It would become a stale statement in a critical-path gating paragraph, created by the integration (review method 6).
   - *Required action:* add H4 (snippet R2). The OLD text occurs exactly once.
3. **Minor (R3). Location:** appH L218, "the identification demanded in the missing step below".
   - *Finding:* After H3, "demanded" asserts the necessity that the package deliberately avoids. This is also created by the integration.
   - *Required action:* add H5 (snippet R3). The OLD text occurs exactly once.
4. **Minor (R4). Location:** C1, the ch17 A paragraph.
   - *Finding:* C1 opens with "Re-deriving without Assumption…", which takes route (b) for granted. In this paragraph route (b) is never stated as meeting the item. The paragraph is surface 1a, so the package's own goal ("all four surfaces name the ch17 item") is not met there.
   - *Required action:* replace the C1 NEW text with snippet R4. This is the same edit, reworded, with no new content.
5. **Minor (proposal record, not manuscript).** Proposal §Result item 3 and the Milestone assessment classify the old sentence as "a false implication [established]". Reclassify it as "loosely worded; misleading implicature" to match the ruling above. No manuscript text is affected.
6. **Optional (O1; P1-F4/P4-F4, recommended).** H2's unqualified "a sub-problem of the second" is not false: route (b) as a whole contains the B chain. But N (kinetic sign) and F depend on the dictionary through other content. Snippet O1 scopes it.
7. **Optional (O2; P3-F1/P4-F3).** H3's insufficiency clause cites only F. G's Missing step (i) (cut identified with ∂M without the dictionary) and B's chart regions are further route-(b) ingredients. Snippet O2 adds "for example" and, optionally, the G clause.
8. **Optional (O3; P5-F5).** Harmonise E1 to "the other critical-path chains".
9. **Optional (O4; P5-F1, citation part).** ch17 uses both the bare `Section~\ref{sec:status-…}` form (L334, L519, L559) and the `Appendix~\ref{app:status}, Section~…` form (L228). Either is acceptable; no change is required.
10. **Routed to batched corrections (pre-existing; not for 294):**
    - P1-F1: appH L399, dangling "named non-existence input".
    - P1-F3: appH L893, status shortened (missing "for the matrix-derived label").
    - P2-F3: appH L2691/L2764, hard-coded "Chapter~5".
    - P3-F2: appH L5402, loose three-way attribution.
    - P4-F2: appH L9645-9648, dangling "label-identification question".
    - P5-F2 / D6-c: ch06 L247-249 and appB L113-115 (narrow to "its branched-cover path integral").
    - P5-F3: ch17 L127-128, "after Problem~A" reads as circular under route (b).
    - P5-F6: ch06 L67-68, "Appendix~\ref{sec:status-A}--…".
    - ch17 L392: hard-coded "Chapter~8".

## Scope of what is established
- **Established (text comparison and content):**
  - The dictionary and the modular identification are distinct objects. Neither is sufficient for or equivalent to the other.
  - The identification is not part of the statement of `ass:dictionary`.
  - The ch17 item has two routes.
  - The algebra is a prerequisite of H_D on nonconstant backgrounds.
  - The two sub-problems do not meet the item by themselves.
- **Unresolved:** whether the sub-problems are strictly necessary for route (b). This depends on the final B and G chains.
- **Unchanged:** Problem A stays OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL. Nothing is DERIVED and nothing is narrowed. **No label change is proposed.**
- **Further ingredients of route (b) (P5-F4, to be recorded).** Beyond the two named sub-problems, route (b) needs:
  - a dictionary-free diamond/region identification, which currently rests on `ass:emergent-op` (ch06 L170-172, assigned to F);
  - G's dictionary-free identification of the cut with ∂M (appH G Missing step (i));
  - B's regions taken off the Poisson-limit chart;
  - a matrix-side attribution of the Chapter 8 operator (F).
- **Avenues, ranked:**
  1. Route (b) for B on the constant block with state variations only. This would test whether the nonconstant-background algebra is avoidable.
  2. Route (b) region/diamond identification without `ass:emergent-op`. This is shared by B and G.
  3. Route (a) beyond the flat Abelian class, through the recorded exits of the kinetic-sign no-go (appH L9785-9786: complex self-dual Θ, the K-cone as the kinetic structure, transfers with inserted background tensors).

## Recommended disposition
Revise to r2 with R1-R4 (O1 is recommended), regenerate the payload with POST hashes for appH (H1-H5), ch17 and ch18, and re-run the cert. After the gatekeeper accepts r2, the text goes to the author for the D6 approval.

## Corrected snippet
No new physics or assumptions are needed for any of these. LF is shown; apply as CRLF.

**R1. In the H3 NEW block, replace**
```latex
Chapter~\ref{ch:heat-kernel} to Presentation~A. Until one route is
complete, Chapter~\ref{ch:heat-kernel} computes a heat kernel in a
theory whose relation to Chapter~\ref{ch:matrix-action} is still
Assumption~\ref{ass:dictionary}.
```
**with**
```latex
Chapter~\ref{ch:heat-kernel} to Presentation~A.
Chapter~\ref{ch:heat-kernel} computes a heat kernel in a theory whose
relation to Chapter~\ref{ch:matrix-action} is
Assumption~\ref{ass:dictionary}; route~(a) would derive that relation,
and route~(b) would re-derive the chains of the other critical-path
problems without it.
```

**R2. New edit H4 (appH L4908; OLD occurs once). Replace**
```latex
the matrix algebra is the missing step of Problem~A.
```
**with**
```latex
the matrix algebra is part of the missing step of Problem~A.
```

**R3. New edit H5 (appH L218; OLD occurs once). Replace**
```latex
the identification demanded in the missing step below
```
**with**
```latex
the identification named in the missing step below
```

**R4. Replace the C1 NEW block with**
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

**O1 (recommended). In the H2 NEW block, replace**
```latex
matrix-to-modular map, a sub-problem of the second, remains unproved.
```
**with**
```latex
matrix-to-modular map, a sub-problem of the second for the chains
that use the algebra of Definition~\ref{def:rhoD}, remains unproved.
```

**O2 (optional). In H3, replace**
```latex
and the two do not meet the item by themselves: the chain of Problem~F
```
**with**
```latex
and the two do not meet the item by themselves; for example, the chain
of Problem~F
```
Optionally, also insert after "to Presentation~A" (before R1's new sentence): "; and the chain of Problem~G requires an identification of a Presentation-A cut with \(\partial M\) without Assumption~\ref{ass:dictionary} (Section~\ref{sec:status-G})". If inserted, change the final "." of that sentence accordingly. Verify `sec:status-G` exists before use.

**O3 (optional). In the E1 NEW block, replace** `or the critical-path chains re-derived without it` **with** `or the other critical-path chains re-derived without it`.

All of these touch no status token, no label and no criterion text. r2 must re-confirm that with the generator's token and label controls and a fresh cert.
