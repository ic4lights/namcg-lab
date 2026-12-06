# Proposal 178-ch01-ch04-appF-housekeeping, round 1

## Result

This package makes housekeeping corrections in three files: `chapters/ch01-geometrogenesis.tex`, `chapters/ch04-vierbein-emergence.tex` and `chapters/appF-field-equation.tex`. Each item below was checked again on the current tree, after item 177. All four are real, so none is dropped. Item 3 is narrower than the follow-up note said.

1. **ch04 L269–274 (tier overstatement and hard-coded numbers). Confirmed.** The text says "Chapters~8 and~11 compute pieces of it". This overstates both chapters. `thm:Geff` is a truncated identity that "supplies no physical value or sign until the sector data … are specified and evaluated". `thm:conservation` gives only joint conservation, and its Remark and §`sec:ch11-Tent` call the entropic-stress split phenomenological. The sentence is re-tiered, and `\ref{ch:heat-kernel}` and `\ref{ch:conservation}` replace the numbers 8 and 11.
2. **"Conserved extra tensor" (minor M3-type misstatement). Confirmed in three places within scope.** The places are the ch01 L308 sentence, the appF title, and the appF one-line summary at L93. The summary ("a divergenceless entanglement stress") asserts separate conservation, which `thm:conservation` explicitly does not imply. All three are changed to match the theorem. The first paragraph of appF ("the infrared field equation of Theorems mT–conservation … introduces no new hypothesis") was checked and is correct, so it stays unchanged.
3. **ch01 L330–332 (Chapters 16 and 17). Confirmed, but only half swapped.** Chapter `ch:falsifiers` really does restate the chain (§`sec:ch16-chain`, "The chain, with theorem numbers"), so that clause was correct. The error is "Chapter~17 lists what would falsify the framework". That list is in `ch:falsifiers`; `ch:agenda` says what would complete the framework ("Chapter~16 said what would kill the theory. This chapter says what would complete it."). The fix keeps the correct clause and uses `\ref` for both chapters.
4. **ch01 L268 `Problem~\ref{sec:status-B}`. Confirmed.** The aux file gives `sec:status-B` → `L.2`, so the text prints "Problem L.2". The same defect occurs at ch01 L279, `Problem~\ref{sec:status-I}`, which prints "Problem L.9", in the same file and paragraph group. Both are harmonized to the letter-plus-section form.

No mathematics is added. No status, priority or completion label changes, and no label is added or removed.

## Target and status

- This is housekeeping and correction. It is not a critical-path derivation. The problems referred to keep their labels as they stand in the problem-ledger appendix:
  - B (`sec:status-B`): "Status: OPEN. Priority: CRITICAL PATH."
  - F (`sec:status-F`): "Status: OPEN. Priority: CRITICAL PATH."
  - I (`sec:status-I`): "Status: OPEN. Priority: OPTIONAL falsifiable phenomenological".
- Origin:
  - `proposals/177-ch01-ch04-tier-anchor-correction/review-r1.md`, Findings: four "Minor, not required" items.
  - Frontier edges `CORR.ch04-compute-pieces-L270`, `CORR.ch01-conserved-extra-tensor`, `CORR.ch01-ch16-ch17-role-swap` and `CORR.ch01-problem-ref-L262`.
- **Line-number discrepancy (flagged).** The dispatch gave ch01 lines L262, L302 and L324–326. On the current tree (ch01 sha1 `d823e999…`, which includes item 177) these are **L268, L307–310 and L330–332**. The dispatch line numbers are 6 lines low; the text matches verbatim. The ch04 lines L269–274 match.
- Dependencies: none. The edits are text-only and touch no shared passage with the active appH chain.

## Source reading

This round used digest + targeted reads. It is not a full scan, and no definition, assumption, scope statement or status passage is changed.

Files read in full:
- `chapters/ch01-geometrogenesis.tex`
- `chapters/ch04-vierbein-emergence.tex`
- `chapters/appF-field-equation.tex`

Passages read:
- `thm:Geff`, with its surrounding §`sec:ch8-a1` and the remark that follows it (ch08 L150–240);
- `thm:conservation`, with §`sec:ch11-noether` and §`sec:ch11-Tent` (ch11 L80–300);
- the opening and §`sec:ch16-chain` of ch16;
- the opening of ch17 and the labels `sec:ch17-closed` and `sec:ch17-done`;
- the appH headers and status lines for B, F and I.

The aux records for `sec:status-B`, `sec:status-I`, `ch:falsifiers` and `ch:agenda` were also checked.

PRE hashes were taken again before editing:

| file | sha1 | bytes |
|---|---|---|
| ch01 | `d823e999acd49774a63a10a13f3e9eec7de5baac` | 16920 |
| ch04 | `8c812aee6f8e70e9cdb58ece21240af65a2171e4` | 19570 |
| appF | `1628b18ac23b1059d0539daef8734c987ef462aa` | 3211 |

The ch01 and ch04 hashes match the dispatch. `git diff --stat -- chapters/appF-field-equation.tex` printed nothing, so appF is clean against HEAD.

## Research and reasoning

**Item 1.** `thm:Geff` (ch08 L185–216) gives the Euclidean curvature coefficient \(C_R^E\) for *specified* operators, weights, cutoffs and scheme. It then says the identity "supplies no physical value or sign until the sector data, thresholds, counterterms, and continuation are specified and evaluated". The remark that follows calls the parameterization "a conditional notation, not … a computed result". So Chapter `ch:heat-kernel` does not "compute" an Einstein–Hilbert term.

`thm:conservation` (ch11 L115–136) concludes only \(\nabla^\mu(T^{\rm matter}+T^{\rm tensor}+T^{\rm ent})_{\mu\nu}=0\), and adds "Separate conservation of any one summand is not implied". §`sec:ch11-Tent` defines the rev/irrev split as "phenomenological unless its second term is identified by a dynamical response calculation". So Chapter `ch:conservation` does not compute the entropic stress either.

The ch04 sentence also claims "pieces of \(\mathcal G_{\mu\nu}\)" are computed. The replacement says only that those chapters bear on pieces conditionally, and states what each theorem does and does not give. ch04 L383 already lists "\(\mathcal G_{\mu\nu}\) has been computed" among the statements that are not theorems, so the corrected sentence agrees with it.

**Item 2.** "Conserved extra tensor" reads as \(\nabla^\mu T^{\rm extra}_{\mu\nu}=0\). Under its hypotheses, `thm:conservation` gives only the total, and its proof says "Noether's theorem constrains only the sum that couples to \(g_{\mu\nu}\)". Even in the appF infrared reading, where \(T^{\rm tensor}\) is absorbed into the Einstein tensor (appF L55–56), the entanglement stress is not separately conserved by any stated result. With a non-zero irreversible part it exchanges energy with matter (ch11 `prop:allowed-drag`).

The replacements therefore state that conservation holds jointly, or for the total. They avoid the stronger negative "is not conserved", which the theorem does not assert either: it says separate conservation is "not implied". The appF title drops "Conserved" and keeps the label `app:field-eq`. The appF one-line summary at L93 had the same defect in a stronger form ("divergenceless entanglement stress"), so it is fixed in the same way.

**Item 3.** Checked against ch16 L1–40: the title is "Assumptions, Predictions, and Falsifiers", there is §`sec:ch16-chain`, and the learning outcomes include "enter Chapter~17 knowing which open calculations…". The ch17 opening reads: "Chapter~16 said what would kill the theory. This chapter says what would complete it." The replacement wording for ch17 ("lists the open calculations and states what would have to be derived before the framework may be called complete") paraphrases its learning outcomes 2–3 and its title "Open Calculations and a Research Agenda". It names no critical-problem list, which follows the convention of not fixing that list in text.

**Item 4.** `\newlabel{sec:status-B}{{L.2}…}` and `\newlabel{sec:status-I}{{L.9}…}`, so "Problem~\ref{…}" prints "Problem L.2" / "Problem L.9". ch01 L64, from item 177, uses "Problem~F (Section~\ref{sec:status-F})". ch04 L336 uses "(Problem~F, Section~\ref{sec:status-F})" inside parentheses. I use the comma form inside an existing parenthesis at L268, which avoids nested parentheses, and the bracket form in running text at L279. Both put the letter first, followed by a section `\ref`.

**Out-of-scope occurrences (not edited, recorded for a follow-up).** The scope is restricted to ch01, ch04 and appF, and appH is held by another chain. These occurrences were found and left alone:
- **"Conserved extra tensor" or a separately divergenceless entanglement stress:**
  - `appE-rar-bridge.tex` L15–16: "Einstein gravity plus a conserved extra tensor";
  - `appJ-summary.tex` L118: "a divergenceless entanglement stress";
  - `ch18-epilogue.tex` L6: "plus a divergenceless entanglement stress".

  `appJ` L33–35, which says the *total* is divergenceless, is correct.
- **`Problem~\ref{sec:status-I}` printing "Problem L.9":** 15 further sites, in appC L168, ch02 L486, ch06 L343, ch10 L415, ch11 L227/326/332/368, ch13 L408, ch14 L29/150/199/313/363 and ch17 L593.
- **Hard-coded chapter numbers in the scoped files outside the four items:** for example ch01 L146/154/174/178/201/206/211/271/319–328, appF L44 ("Chapter~11 requires") and appF L87 ("Chapter~14"). They are left alone to keep this change minimal.

Literature: none is cited or needed.

## Claim classification

- **Established (textual comparison):**
  - `thm:Geff` supplies no physical value of \(\Geff\);
  - `thm:conservation` concludes only joint conservation and says separate conservation is not implied;
  - §`sec:ch11-Tent` calls the split phenomenological;
  - ch16 contains both the chain and the falsifiers, and ch17 is the completion agenda;
  - `\ref{sec:status-B}` and `\ref{sec:status-I}` print L.2 and L.9.
- **Correction of a materially false claim (minor, M3 type):**
  - ch01 L308 "conserved extra tensor";
  - appF title;
  - appF L93 "divergenceless entanglement stress".
- **Housekeeping:** items 1, 3 and 4. Item 1 is also a tier overstatement of the same kind as item 177.
- **Not claimed:** that the entanglement stress is *not* separately conserved, which is left undetermined.

## Proposed changes

All edits are whole-line, exactly-once byte replacements made by `edit178_r1.py`. Text outside the quoted blocks is unchanged byte for byte; the script asserts this through prefix and suffix equality. PRE ch01, ch04 and appF all lack a final newline, and POST keeps that.

### `chapters/ch04-vierbein-emergence.tex`: item 1, PRE L269–274 (POST L269–279)

Old (verbatim):
```latex
emergent geometry, beyond the kinematic \(\Theta\) correction. At
this stage of the book it is a name, not a formula. Chapters~8
and~11 compute pieces of it: the Einstein--Hilbert term from the
heat kernel, and the entropic stress tensor from mutual information.
Until those calculations exist, \(\mathcal{G}_{\mu\nu}\) must not be
assigned a phenomenology.
```
New:
```latex
emergent geometry, beyond the kinematic \(\Theta\) correction. At
this stage of the book it is a name, not a formula. Later chapters
bear on pieces of it only conditionally.
Theorem~\ref{thm:Geff} of Chapter~\ref{ch:heat-kernel} is a truncated
identity for the curvature coefficient that supplies no physical value
of \(\Geff\) (Problem~F, Section~\ref{sec:status-F}).
Theorem~\ref{thm:conservation} of Chapter~\ref{ch:conservation} gives,
under its hypotheses, only the joint conservation of the total stress;
it does not determine the form of the entropic stress built from
mutual information. Until those pieces are evaluated,
\(\mathcal{G}_{\mu\nu}\) must not be assigned a phenomenology.
```
The first line is kept unchanged so that the anchor is a whole-line block. The paragraph header at L266–268 and the definition that follows from L276 are kept.

### `chapters/ch01-geometrogenesis.tex`

**Item 4, PRE L268.** The preceding line, L267, is kept.

Old:
```latex
remains open (Problem~\ref{sec:status-B}).
```
New:
```latex
remains open (Problem~B, Section~\ref{sec:status-B}).
```

**Item 4, same defect, PRE L279–280.** The text is reflowed over two lines. L281 "\section{How the later phenomenology…" is kept.

Old:
```latex
remains open in Problem~\ref{sec:status-I}. If the reader treats the
Python drag as the theory, the book has failed.
```
New:
```latex
remains open in Problem~I (Section~\ref{sec:status-I}). If the reader
treats the Python drag as the theory, the book has failed.
```

**Item 2, PRE L307–310 (POST L307–313).** The paragraph header line is kept verbatim, and L312–314 "None of these is a substitute…" is kept.

Old:
```latex
\paragraph{Vacuum backreaction in galaxies and compact binaries.}
The same conserved extra tensor sources a modification of Poisson's
equation; a phenomenological drag in compact binaries is tested as a
separate assumption, not derived from that tensor.
```
New:
```latex
\paragraph{Vacuum backreaction in galaxies and compact binaries.}
The entanglement stress \(\Tent_{\mu\nu}\)
of~\eqref{eq:conservation-preview}, whose conservation is established
only jointly with the matter and tensor stresses
(Theorem~\ref{thm:conservation}), sources a modification of Poisson's
equation; a phenomenological drag in compact binaries is tested as a
separate assumption, not derived from that tensor.
```

**Item 3, PRE L330–332 (POST L333–337).** The "Chapters~12--15 are applications" line above and the `\paragraph{Prerequisites.}` line below are kept.

Old:
```latex
Chapter~16 restates the whole derivation as a single chain. Chapter~17
lists what would falsify the framework. Read Chapter~17 before deciding
that the theory is closed.
```
New:
```latex
Chapter~\ref{ch:falsifiers} restates the whole derivation as a single
chain and lists what would falsify the framework.
Chapter~\ref{ch:agenda} lists the open calculations and states what
would have to be derived before the framework may be called complete.
Read Chapter~\ref{ch:agenda} before deciding that the theory is closed.
```

### `chapters/appF-field-equation.tex`

**Item 2, PRE L1, the title.** `\label{app:field-eq}` at L2 is kept. The first paragraph, L4–6, was checked and is unchanged.

Old:
```latex
\chapter{Einstein Gravity Plus a Conserved Extra Tensor}
```
New:
```latex
\chapter{Einstein Gravity Plus Extra Stress Tensors}
```

**Item 2, PRE L92–94, the end of the file with no final newline.** `\section{One-line summary}` at L91 is kept.

Old:
```latex
Einstein equates curvature to ordinary stress. NAMCG equates
the same curvature to ordinary stress plus a divergenceless
entanglement stress of baryonic regions.
```
New:
```latex
Einstein equates curvature to ordinary stress. NAMCG equates
the same curvature to ordinary stress plus an entanglement stress
of baryonic regions. Theorem~\ref{thm:conservation} makes the total
stress divergenceless; it does not make the entanglement stress
separately divergenceless.
```

No stale passages remain within scope. The out-of-scope stale passages are listed under Research and reasoning.

## Verification scripts

Files in `proposals/178-ch01-ch04-appF-housekeeping/`:
- **`mkblocks_r1.py`** writes the 14 old and new source blocks from Python raw strings, as ASCII with LF.
- **`edit178_r1.py`** does the following:
  - pins the PRE sha1 and byte count of each file;
  - for each of the 7 edits, asserts that the old block equals the PRE line slice and occurs exactly once;
  - checks the stale phrases: each occurs exactly once in PRE (the positive control fires) and none occurs in POST;
  - checks that a second replacement fails (exactly-once control);
  - checks that the bytes before and after each block are unchanged;
  - handles the end-of-file block with no final CRLF;
  - writes the spliced files.
- **`make178.py`** does the following:
  - for each new block:
    - runs `pk.check_payload`: all guards CLEAN and every CTRL FIRED, including escape-tail, double-backslash-cmd, orphan-name, process-language, closure-claim, new-label and long-inline;
    - checks backslash survival and backslash counts;
    - checks the `\ref` pins, with every label defined;
    - checks that no hard-coded `Chapter~<digit>` and no `Problem~\ref{` remain, each guard with its own positive control;
  - then, per file:
    - checks that no `\ref` is unresolved in POST, with a positive control;
    - checks that the status vocabulary is unchanged, with a positive control;
    - checks that the `\label` list is unchanged;
    - checks that there is no BOM, no bare LF and no added non-ASCII, and that the final-newline form is preserved.
- **`make178-r1.out`** and **`cert178-r1.out`** are the saved outputs.

Reproduction pack, run from the repository root:
```
python proposals/178-ch01-ch04-appF-housekeeping/mkblocks_r1.py
python proposals/178-ch01-ch04-appF-housekeeping/make178.py        # expect: MAKE178 PASS
python scripts/payload_kit.py cert <scratch-outside-repo> \
  chapters/ch01-geometrogenesis.tex=proposals/178-ch01-ch04-appF-housekeeping/ch01-spliced-r1.tex \
  chapters/ch04-vierbein-emergence.tex=proposals/178-ch01-ch04-appF-housekeeping/ch04-spliced-r1.tex \
  chapters/appF-field-equation.tex=proposals/178-ch01-ch04-appF-housekeeping/appF-spliced-r1.tex \
  --probe "Einstein Gravity Plus Extra Stress Tensors" --probe "Problem B, Section" \
  --probe "Problem I (Section" --probe "only jointly with the matter and tensor stresses" \
  --probe "separately divergenceless" --probe "bear on pieces of it only conditionally"
```
Expected invariant output:
- `payload guards: CLEAN` ×7, no `CTRL-DEAD`, `ref pins: OK` ×7, and `backslash survival … OK` ×7.
- Per-edit OLD and NEW sha1:

| edit | OLD sha1 | NEW sha1 |
|---|---|---|
| ch04-A | `37e0042a…` | `263889e0…` |
| ch01-E | `6c46aca0…` | `9363a32d…` |
| ch01-I | `1c1c9149…` | `0dc170d8…` |
| ch01-B | `d8270304…` | `fea3afa8…` |
| ch01-F | `de39c15f…` | `33b6350c…` |
| appF-C | `e52b8c0b…` | `0d5a2f22…` |
| appF-D | `00b6d7f7…` | `ba95ecaf…` |

- PRE and POST per file:

| file | PRE sha1 | PRE bytes | POST sha1 | POST bytes | delta |
|---|---|---|---|---|---|
| ch01 | `d823e999acd49774a63a10a13f3e9eec7de5baac` | 16920 | `c4c548a3e7dc140443916fa3985bb68c271c483f` | 17272 | +352 |
| ch04 | `8c812aee6f8e70e9cdb58ece21240af65a2171e4` | 19570 | `362759b558e8fcd54552d30be1de4058a3845ca8` | 19910 | +340 |
| appF | `1628b18ac23b1059d0539daef8734c987ef462aa` | 3211 | `ccbc82a191eb9d8798be13390f9cb631c7e58624` | 3333 | +122 |

- For each file: unresolved `\ref` PRE 0, POST 0; `CTRL-FIRED ref-resolution`; status vocabulary UNCHANGED (all zeros in these three files; the control fires); labels unchanged (22 / 35 / 6); BOM False; bare LF 0.
- `MAKE178 PASS`.
- CERT:
  - `rc=[0, 0, 0, 0]`;
  - 0 undefined citations, 0 undefined references and 0 multiply defined;
  - bibtex `Warning--` 0;
  - `Overfull hbox: total 0, > 2.0pt 0`;
  - 507 pages;
  - probes 3 / 1 / 1 / 1 / 1 / 1 (the title prints in the TOC, the heading and the running head);
  - throwaway `git diff --check` rc=0, and its control FIRED;
  - `CERT PASS`.

## Decisions Taken

- **Problem-reference form.** Use "(Problem~B, Section~\ref{…})" inside an existing parenthesis, which matches ch04 L336 and avoids nested parentheses. Use "Problem~I (Section~\ref{…})" in running text, which matches ch01 L64. Both print the letter and a resolvable section. Rejected: a single form for both, because it would produce nested parentheses at L268.
- **The second Problem~\ref site in ch01 (L279) is included.** It is the same defect in the same file and the same section, with zero added risk. The 15 sites outside scope are recorded rather than edited, because the scope is restricted.
- **appF title "Einstein Gravity Plus Extra Stress Tensors".** Rejected: "…Jointly Conserved Extra Stress", which is unclear about what it is joint with; and "…Conserved Only in Total", which in a title reads as an asserted negative. The conservation content stays in the body, at eq. `eq:appF-cons` and in the corrected summary.
- **Wording "established only jointly" and "does not make … separately divergenceless", rather than "is not separately conserved".** The theorem says separate conservation is "not implied". It does not refute it.
- **Item 3 is a partial swap.** The correct "restates the chain" clause is kept for `ch:falsifiers`, and only the falsifier role is moved there.
- Hard-coded chapter numbers elsewhere in the scoped files are not changed, to keep the change minimal.

## Milestone assessment

This package is routine. Item 2 corrects a minor misstatement of what `thm:conservation` establishes, of the M3 correction type in scale only. It changes no derived result and no dependency.

## Status-label recommendation

Unchanged. The critical-path set is as stated in Chapter 17 and in the problem-ledger appendix: A, B, C, D1, E, F, G-derived and N. No label is affected: B is OPEN/CRITICAL PATH, F is OPEN/CRITICAL PATH and I is OPEN/OPTIONAL, all unchanged.

## Author decision needed

None.

## Remaining open step

Follow-up housekeeping, outside this scope:
1. "Conserved extra tensor" or "divergenceless entanglement stress" in `appE-rar-bridge.tex` L15–16, `appJ-summary.tex` L118 and `ch18-epilogue.tex` L6.
2. `Problem~\ref{sec:status-I}` at 15 sites: appC, ch02, ch06, ch10, ch11 ×4, ch13, ch14 ×5 and ch17.
3. Optionally, `\ref` for the remaining hard-coded chapter numbers in ch01 and appF.

## Special instructions for the gatekeeper

- Check that "established only jointly" and "does not make … separately divergenceless" do not overstate into "is not conserved".
- Check that the ch04 replacement does not claim that `thm:conservation` computes anything about \(\mathcal G_{\mu\nu}\).
- Check the ch17 paraphrase against ch17's learning outcomes.
- The appF title change alters the running head and TOC text, but not `app:field-eq`. ch11 L139 ("Einstein-plus-extra-tensor form") stays consistent.
- The ch01 line numbers in the dispatch were 6 lines low. The verbatim text was matched, not the line numbers.
- `__pycache__/`, if present, was created by importing `edit178_r1.py` and is not part of the package.
