VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 0/1

## Verdict
Five of the six corrections can be integrated as they stand. The ch04 re-tiering sentence needs one change first. As written, it implies that Chapter `ch:conservation` says nothing about the form of the entropic stress. In fact that chapter defines it by metric variation (`eq:Tent-var`, and learning outcome 2) and never evaluates it. The ch04 sentence must say both.

## Source reading
- **Mode:** digest + targeted reads. I did not do a full scan myself in this round.
- **Digest:** `dirty-chapters` is expected. The chapters/ diff shows integrations 175 and 177 still uncommitted in ch01, ch04 and ch13, plus appH and bib changes that predate 178. I re-hashed the PRE pins directly against the working tree, and all three match the dispatch:
  - ch01 `d823e999…` / 16,920
  - ch04 `8c812aee…` / 19,570
  - appF `1628b18a…` / 3,211
- **appF is clean against HEAD.** `git diff --stat` lists no change.
- **Read in full:**
  - `chapters/ch01-geometrogenesis.tex` (395 lines)
  - `chapters/ch04-vierbein-emergence.tex` (449 lines)
  - `chapters/appF-field-equation.tex` (94 lines)
- **Targeted reads:**
  - `thm:Geff` and Remark `eq:Geff-structure`: ch08 L180–235.
  - ch11 L1–340: the learning outcomes, §`sec:ch11-split` including `eq:Tent-var`, §`sec:ch11-noether`, `thm:conservation` with its last sentence and proof, Remark "The real hypothesis", §`sec:ch11-Tent`, `prop:allowed-drag`, and §`sec:ch11-exchange` with `eq:exchange`.
  - `def:Uent`: ch06 L292–301.
  - ch16 L1–45 and its section list.
  - ch17 L1–45.
- **Records and searches:**
  - The aux records for every label used.
  - Repository-wide greps for the old title, "conserved extra", "divergenceless entanglement", "extra-tensor", `app:field-eq`, `\nameref`, and `frontmatter/` and `namcg-book7.tex`.
  - `scratch/gk174/scan-S5.md`, items 11, 15, 16, 19, 22 and R1.
  - The 175 and 177 reviews and their ledger entries, for classification precedent.
- **Protocol 3(c).** The appF title states what the appendix contains, and the ch01 L330–332 sentence states where the completion criterion lives. To be conservative I treat both as scope-adjacent statements, so 3(c) applies. I judge it satisfied on the same basis as item 177:
  - the ordinal-98 full-scan records S1–S5 (COMPLETE 29/29);
  - the reviewed deltas since then (174, 175, 177);
  - my own repository-wide greps for every phrase and label this package touches. These found:
    - one title occurrence (appF L1 only);
    - no `\nameref` anywhere;
    - two uses of `\ref{app:field-eq}` (ch11 L141, ch13 L153). Both print only the letter "F", and both sit next to the phrase "Einstein-plus-extra-tensor form", which stays consistent with the new plural title.

  No new full scan is claimed. The 5-item cadence (98 → 103) is not due at ordinal 102.

## Claim under review
These are housekeeping and correction edits to merged prose. No critical-path problem is targeted. The problems they refer to keep their labels, quoted verbatim from the problem-ledger appendix and confirmed in the proposal and the aux titles:
- B (`sec:status-B`): `Status: OPEN. Priority: CRITICAL PATH.`
- F (`sec:status-F`): `Status: OPEN. Priority: CRITICAL PATH.`
- I (`sec:status-I`): `Status: OPEN. Priority: OPTIONAL falsifiable phenomenological`

The claims are:
1. **ch04 L269–274.** "Chapters~8 and~11 compute pieces of [𝒢]" overstates both chapters. The sentence is re-tiered, and the chapter numbers become `\ref`s.
2. **"Conserved extra tensor" (ch01 L308), the appF title, and the appF L93 summary "divergenceless entanglement stress".** All three assert separate conservation, which `thm:conservation` explicitly does not give. All three are corrected.
3. **ch01 L330–332.** The roles of ch16 and ch17 were partly swapped.
4. **ch01 L268 and L279.** `Problem~\ref{sec:status-X}` prints "Problem L.2" and "Problem L.9".

## Checks performed
**Defects, independently verified:**
1. **ch04.**
   - `thm:Geff` (ch08 L186–216) ends: "this identity supplies no physical value or sign until the sector data, thresholds, counterterms, and continuation are specified and evaluated".
   - The Remark that follows calls it "a conditional notation, not … a computed result".
   - `thm:conservation` concludes only `eq:cons-thm` and says "Separate conservation of any one summand is not implied."
   - "Compute" is therefore an overstatement for both chapters. It also contradicts ch04 L383, which lists "𝒢_{μν} has been computed" among the non-theorems. **Confirmed.**
2. **"Conserved extra tensor".**
   - ch01 L308 refers back to the `\Tent` of `eq:conservation-preview`.
   - The appF L93 summary attributes divergencelessness to the entanglement stress alone.
   - `thm:conservation`'s last sentence and `eq:exchange` (ch11 L313) show that the theorem allows exchange between the summands.

   **Confirmed: a merged misstatement of what a theorem gives.**
3. **ch16 and ch17 roles.**
   - ch16 has §`sec:ch16-chain`, "The chain, with theorem numbers", and §`sec:ch16-kill`, "What would kill the framework".
   - ch17 begins: "Chapter~16 said what would kill the theory. This chapter says what would complete it."
   - **Confirmed.** Only the falsifier clause was wrong, so the partial swap is the correct minimal fix.
4. **Printed Problem references.** The aux records are `\newlabel{sec:status-B}{{L.2}…}` and `\newlabel{sec:status-I}{{L.9}…}`. **Confirmed.**

**Replacements:**
- The ch01, appF and Problem-reference replacements are accurate and minimal. "Established only jointly" and "does not make … separately divergenceless" match "not implied" exactly; neither asserts non-conservation.
- The appF title "Extra Stress Tensors" is accurate. `eq:appF-NAMCG` adds two extra sources, `T^tensor` and `T^ent` (the latter split into rev and irrev parts), to `T^matter`.
- The ch17 paraphrase matches ch17 learning outcome 3 ("what would have to be true before NAMCG may be described as finished").
- The ch04 sentence is discussed under Findings.

**`\ref` targets (aux):**

| label | prints | target title |
|---|---|---|
| `ch:heat-kernel` | 8 | "Heat kernel and Geff" |
| `ch:conservation` | 11 | |
| `ch:falsifiers` | 16 | |
| `ch:agenda` | 17 | |
| `thm:Geff` | 8.2 | |
| `thm:conservation` | 11.1 | |
| `sec:status-B` | L.2 | |
| `sec:status-F` | L.6 | |
| `sec:status-I` | L.9 | |
| `eq:conservation-preview` | 1.6 | |

All resolve to the intended targets.

**Mechanics** (run in an out-of-repo mirror, `C:\Users\redgi\AppData\Local\Temp\claude\e183f96696156b12\9cd9332b-cbe9-4fa7-8f0d-ee67449c893c\scratchpad\m178`, so the proposal folder was not rewritten):
- **Reproduction pack.** `mkblocks_r1.py` and `make178.py` both returned rc=0 and `MAKE178 PASS`. The output is byte-identical to `make178-r1.out`. I counted `payload guards: CLEAN` ×7 and `CTRL-DEAD` 0. All 14 block files and all 3 spliced files are byte-identical to the submitted ones.
- **POST hashes** match the pins: ch01 `c4c548a3…`/17,272; ch04 `362759b5…`/19,910; appF `ccbc82a1…`/3,333.
- **Independent diff.** I diffed the live PRE against POST. Only the seven stated spans differ, each matched exactly once (enforced by the script's exactly-once control, which FIRED).
- **Byte hygiene.** All three POST files are CRLF with bare LF 0, BOM none, non-ASCII 0 and trailing whitespace 0. The no-final-newline form is preserved, as in PRE.
- **`python scripts/payload_kit.py selftest`:** `SELFTEST PASS (23 positive controls fired)`.
- **Out-of-repo certificate** over the current tree (appH `5ad72b56…`, bib `1acf6e41…`) with all three POST files:
  - rc `[0,0,0,0]`;
  - 0 undefined citations, 0 undefined references, 0 multiply defined;
  - bibtex `Warning--` 0;
  - Overfull hbox total 0 (> 2pt: 0);
  - 507 pages, 3,671,388 bytes;
  - probes 3/1/1/1/1/1;
  - `git diff --check` rc 0, and its control FIRED;
  - `CERT PASS`, identical to `cert178-r1.out`.
- `git status` was unchanged afterwards.

**Status and wording:** no label vocabulary changed (the counts are zero in all three files before and after), no process language, no fixed critical-problem list, and no label added or removed (22/35/6).

**Citations:** none.

## Findings
1. **Severity: major (required). Location: ch04 POST L276–278**, "Theorem~\ref{thm:conservation} … only the joint conservation of the total stress; it does not determine the form of the entropic stress built from mutual information."
   - *Finding.* Read literally about the theorem, the clause is true. But it replaces a claim about what Chapter 11 does, and it leaves the reader thinking Chapter `ch:conservation` supplies nothing on the entropic stress. In fact ch11 §`sec:ch11-split` defines `\Tent_{μν}` by metric variation of the mutual-information potential, `eq:Tent-var`, and learning outcome 2 reads "obtain `\Tent_{μν}` by metric variation of `U_ent`". ch11 never evaluates it: no explicit `\Tent_{μν}` appears in ch11 beyond `eq:Tent-var` and the phenomenological rev/irrev split `eq:Tent-split`. So "built from mutual information … does not determine the form" sits uneasily next to ch11's own learning outcome.
   - *Reason.* The point of the re-tiering is to describe ch11 accurately. The correct tier is *defined, not evaluated*, not *nothing determined*.
   - *Required action.* Use the corrected snippet below, or an equivalent that states the definition and that it is not evaluated. Then regenerate the ch04 POST, pin it, and re-certify. Note that `eq:Tent-var` becomes a new ref pin.
2. **Severity: minor (optional). Location: ch01 POST L309**, "whose conservation is established only jointly".
   - *Finding.* `thm:conservation` holds under its hypotheses; Remark "The real hypothesis" names diffeomorphism-scalarity of `S_ent`. The citation in parentheses carries that conditionality implicitly, and ch01 L58 ("The later chapters argue that …") scopes the context, consistent with accepted item 177.
   - *Optional action.* "established, under the hypotheses of Theorem~\ref{thm:conservation}, only jointly …". This is not required.
3. **Severity: minor (record only). Out-of-scope stale occurrences, correctly listed by the proposal:**
   - `appE-rar-bridge.tex` L16, "conserved extra tensor";
   - `appJ-summary.tex` L118 and `ch18-epilogue.tex` L6, "divergenceless entanglement stress";
   - 15 further `Problem~\ref{sec:status-I}` sites.

   None of these is in the S5 records. They are suitable for a follow-up package of the same kind. No action is needed in this item.

No other findings. Items 2–4 and the `thm:Geff` half of item 1 are accurate and minimal.

## Scope of what is established
- **Established by textual comparison:**
  - `thm:Geff` supplies no physical value of `\Geff`;
  - `thm:conservation` gives only joint conservation, and separate conservation is "not implied";
  - ch11 defines `\Tent` variationally (`eq:Tent-var`) and does not evaluate it;
  - ch16 carries both the chain and the falsifiers, and ch17 carries the completion agenda;
  - `Problem~\ref{sec:status-*}` prints section numbers.
- **Classification:**
  - Item 2 (ch01 L308, appF title, appF L93) corrects a merged claim that misstates what a theorem establishes. That is M3 in kind and matches the 175 and 177 precedent, so `PRIOR-CLAIM-ERROR` is flagged.
  - Item 1 is a tier overstatement of exactly item 177's type, so it is M3 as well.
  - Items 3 and 4 are housekeeping: a misdescribed chapter role and printed references.
  - None of the corrected text was load-bearing for any derivation, and nothing downstream depends on separate conservation of `\Tent`.
- **Milestone consequence:** M3 stops the loop under `MILESTONE.md`. The correction is already contained in this package, and no theorem, dependency or status changes.
- B and F stay OPEN / CRITICAL PATH, and I stays OPEN / OPTIONAL. No label change is proposed. This is not a breakthrough.

## Recommended disposition
Revise ch04 only. The other two files can be integrated as pinned.

| file | PRE sha1 / bytes | POST sha1 / bytes | disposition |
|---|---|---|---|
| ch01 | `d823e999acd49774a63a10a13f3e9eec7de5baac` / 16,920 | `c4c548a3e7dc140443916fa3985bb68c271c483f` / 17,272 | accept as-is (Finding 2 is optional) |
| ch04 | `8c812aee6f8e70e9cdb58ece21240af65a2171e4` / 19,570 | `362759b558e8fcd54552d30be1de4058a3845ca8` / 19,910 | **revise** per Finding 1, then pin the new POST and re-certify |
| appF | `1628b18ac23b1059d0539daef8734c987ef462aa` / 3,211 | `ccbc82a191eb9d8798be13390f9cb631c7e58624` / 3,333 | accept as-is |

In r2, re-run the generator, the selftest and the full-book certificate with all three files. If r2 changes only the ch04 block exactly as below, a mechanical re-check is enough.

## Corrected snippet
This replaces the new ch04 block for PRE L269–274. It adds no new physics or assumptions; every clause restates ch08 L212–215, ch11 L62–72 and ch11 L116–136.

```latex
emergent geometry, beyond the kinematic \(\Theta\) correction. At
this stage of the book it is a name, not a formula. Later chapters
bear on pieces of it only conditionally.
Theorem~\ref{thm:Geff} of Chapter~\ref{ch:heat-kernel} is a truncated
identity for the curvature coefficient that supplies no physical value
of \(\Geff\) (Problem~F, Section~\ref{sec:status-F}).
Chapter~\ref{ch:conservation} defines the entropic stress by metric
variation of the mutual-information potential,~\eqref{eq:Tent-var},
without evaluating it, and Theorem~\ref{thm:conservation} gives, under
its hypotheses, only the joint conservation of the total stress.
Until those pieces are evaluated,
\(\mathcal{G}_{\mu\nu}\) must not be assigned a phenomenology.
```

The ref pins become `thm:Geff` 1, `ch:heat-kernel` 1, `sec:status-F` 1, `ch:conservation` 1, `eq:Tent-var` 1 and `thm:conservation` 1. `eq:Tent-var` is defined once, at ch11 L66.
