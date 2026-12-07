# Proposal 178-ch01-ch04-appF-housekeeping, round 2

## Changes from r1

| review-r1 finding | severity | r2 action |
|---|---|---|
| 1. ch04 POST L276–278: "it does not determine the form of the entropic stress built from mutual information" leaves the reader thinking Chapter `ch:conservation` says nothing on \(\Tent\), although it defines it variationally (`eq:Tent-var`, learning outcome 2) and never evaluates it | major (required) | **Adopted verbatim.** The new ch04 block for PRE L269–274 is the gatekeeper's "Corrected snippet", copied byte for byte. `make178_r2.py` extracts the fenced block from `review-r1.md` and compares it byte for byte: `VERBATIM ... True (738 B / 738 B)`, with a one-word-mutation control (`CTRL-FIRED verbatim`). New ref pin `eq:Tent-var`: 1 use in the block, defined exactly once (`chapters/ch11-conservation.tex` L66), with a positive control. |
| 2. ch01 POST L309: "whose conservation is established only jointly" carries the theorem's conditionality only implicitly | minor (optional) | **Adopted.** The text now reads "whose conservation is established, under the hypotheses of Theorem~\ref{thm:conservation}, only jointly with the matter and tensor stresses, sources …". Keeping the r1 parenthetical "(Theorem~\ref{thm:conservation})" would cite the same theorem twice in one clause, so it is dropped. The block keeps exactly one `\ref{thm:conservation}` (ref pins unchanged: `eq:conservation-preview` 1, `thm:conservation` 1). |
| 3. Out-of-scope stale occurrences (appE L16, appJ L118, ch18 L6, 15 `Problem~\ref{sec:status-I}` sites) | minor (record only) | No action. They remain listed under "Remaining open step". |

All other blocks are unchanged from r1. appF is unchanged: its r2 POST is byte-identical to the r1 POST (`ccbc82a1…`), and the script asserts this.

**File-name note.** The dispatch suggested `new_ch01_E_r2.tex` for the ch01 change. In this package, `E` is the `Problem~B` reference block (L268), which r2 does not change. Finding 2 changes block `B` (L307–310). The revised file is therefore named `new_ch01_B_r2.tex`, which keeps the r1 block letters consistent.

### Diff of changed blocks, r1 → r2 (POST line numbers)

ch04, POST L275–279 (the r2 block spans POST L269–280):
```diff
-Theorem~\ref{thm:conservation} of Chapter~\ref{ch:conservation} gives,
-under its hypotheses, only the joint conservation of the total stress;
-it does not determine the form of the entropic stress built from
-mutual information. Until those pieces are evaluated,
+Chapter~\ref{ch:conservation} defines the entropic stress by metric
+variation of the mutual-information potential,~\eqref{eq:Tent-var},
+without evaluating it, and Theorem~\ref{thm:conservation} gives, under
+its hypotheses, only the joint conservation of the total stress.
+Until those pieces are evaluated,
```
ch01, POST L309–311 (the block spans POST L307–313):
```diff
-of~\eqref{eq:conservation-preview}, whose conservation is established
-only jointly with the matter and tensor stresses
-(Theorem~\ref{thm:conservation}), sources a modification of Poisson's
+of~\eqref{eq:conservation-preview}, whose conservation is established,
+under the hypotheses of Theorem~\ref{thm:conservation}, only jointly
+with the matter and tensor stresses, sources a modification of Poisson's
```

## Result

The result is as in r1, items 1–4, with two wording changes:
- **Item 1** now states the correct tier for Chapter `ch:conservation`: it *defines* \(\Tent_{\mu\nu}\) by metric variation of the mutual-information potential (`eq:Tent-var`) *without evaluating it*. `thm:conservation` gives, under its hypotheses, only joint conservation.
- **Item 2** at ch01 now names the theorem's hypotheses explicitly.

No mathematics is added. No status, priority or completion label changes, and no label is added or removed.

## Target and status

Unchanged from r1. This is housekeeping and correction, not a critical-path derivation. The problems referred to keep their labels in the problem-ledger appendix:
- B (`sec:status-B`): "Status: OPEN. Priority: CRITICAL PATH."
- F (`sec:status-F`): "Status: OPEN. Priority: CRITICAL PATH."
- I (`sec:status-I`): "Status: OPEN. Priority: OPTIONAL falsifiable phenomenological".

Dependencies: none.

## Source reading

Digest + targeted reads. This is not a full scan.
- **Since r1:** `review-r1.md` read in full, and ch11 L1–30 and L58–74 re-read (learning outcome "obtain \(\Tent_{\mu\nu}\) by metric variation of …"; §"Entropic piece" defining `eq:Tent-var` at L66 as \(\Tent_{\mu\nu}=-\tfrac{2}{\sqrt{-g}}\,\delta S_{\rm ent}[g]/\delta g^{\mu\nu}\), with \(S_{\rm ent}[g]=-\int dt\,U_{\rm ent}[g]\)). `grep -n Tent-var chapters/*.tex` returns one definition (ch11 L66) and no other use.
- **PRE re-hashed (all match the dispatch and r1):**
  - ch01 `d823e999acd49774a63a10a13f3e9eec7de5baac` / 16920
  - ch04 `8c812aee6f8e70e9cdb58ece21240af65a2171e4` / 19570
  - appF `1628b18ac23b1059d0539daef8734c987ef462aa` / 3211
- **Certificate tree:** appH `5ad72b56…` and bib `1acf6e41…`, the same as in review-r1.

## Research and reasoning

Unchanged from r1, except for item 1's second clause.

**Item 1.** The re-tiering must describe ch11 accurately. ch11 does give \(\Tent_{\mu\nu}\) a definition: metric variation of the promoted mutual-information potential, `eq:Tent-var`. Beyond that, and the phenomenological rev/irrev split, it supplies no explicit evaluated form. The r2 sentence says exactly this ("defines … without evaluating it"). It also keeps the r1 content on `thm:conservation` (joint conservation of the total stress, under its hypotheses). "Until those pieces are evaluated" now matches both chapters: `thm:Geff` is unevaluated sector data, and `eq:Tent-var` is an unevaluated variation.

**Item 2 (ch01).** "Established, under the hypotheses of Theorem~\ref{thm:conservation}, only jointly" makes the conditionality explicit. Remark "The real hypothesis" names diffeomorphism-scalarity of \(S_{\rm ent}\). The trailing parenthetical citation from r1 became redundant and is removed, so the theorem is cited once.

Literature: none.

## Claim classification

As in r1, with one addition:
- **Established (textual comparison):** ch11 defines \(\Tent_{\mu\nu}\) variationally (`eq:Tent-var`) and does not evaluate it.

Not claimed: that the entanglement stress is not separately conserved.

## Proposed changes

All r1 blocks stand verbatim except the two below. The old blocks, anchors and kept text are as in r1. All edits are whole-line, exactly-once byte replacements by `edit178_r2.py`.

### `chapters/ch04-vierbein-emergence.tex`: item 1, PRE L269–274 (POST L269–280)

Old: as r1 (`old_ch04_A_r1.tex`, verbatim PRE L269–274). New, which is the review-r1 corrected snippet verbatim:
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
Ref pins: `thm:Geff` 1, `ch:heat-kernel` 1, `sec:status-F` 1, `ch:conservation` 1, `eq:Tent-var` 1, `thm:conservation` 1.

### `chapters/ch01-geometrogenesis.tex`: item 2, PRE L307–310 (POST L307–313)

Old: as r1 (`old_ch01_B_r1.tex`). New:
```latex
\paragraph{Vacuum backreaction in galaxies and compact binaries.}
The entanglement stress \(\Tent_{\mu\nu}\)
of~\eqref{eq:conservation-preview}, whose conservation is established,
under the hypotheses of Theorem~\ref{thm:conservation}, only jointly
with the matter and tensor stresses, sources a modification of Poisson's
equation; a phenomenological drag in compact binaries is tested as a
separate assumption, not derived from that tensor.
```
Ref pins: `eq:conservation-preview` 1, `thm:conservation` 1.

The ch01 E, I and F blocks and the appF C and D blocks are unchanged from r1.

## Verification scripts

New files in `proposals/178-ch01-ch04-appF-housekeeping/`. No r1 file was edited.
- **`mkblocks_r2.py`** writes `new_ch04_A_r2.tex` and `new_ch01_B_r2.tex` from raw strings (ASCII, LF).
- **`edit178_r2.py`** does the following:
  - pins the 14 r1 block files by sha1 (`r1 block pins: 14/14 OK`);
  - pins the PRE sha1 and byte count of each file;
  - for each of the 7 edits:
    - checks that the old block equals the PRE line slice and occurs exactly once;
    - checks that the PRE stale phrases occur once each (the control fires) and are gone in POST;
    - checks that a second replacement fails (exactly-once control FIRED);
    - checks that the prefix and suffix bytes are unchanged;
  - for the two revised blocks, runs **r1→r2 stale controls**: the superseded r1 wording is present in the r1 block (FIRED) and absent from both the r2 block and POST. The r1 wordings checked are "it does not determine the form of the entropic stress", "Theorem~\ref{thm:conservation} of Chapter~\ref{ch:conservation} gives", "(Theorem~\ref{thm:conservation}), sources" and "is established⏎only jointly". It also checks that the r2 marker phrases occur exactly once in the block and in POST.
- **`make178_r2.py`** does the following:
  - checks that `new_ch04_A_r2.tex` equals the review-r1 "Corrected snippet" byte for byte, with a mutation control;
  - checks that `eq:Tent-var` is defined exactly once, in ch11, with a positive control (absent label → 0 definitions FIRED);
  - checks that every pinned label has exactly one definition;
  - applies the r1 per-block guards (kit `check_payload` CLEAN with all CTRL FIRED, backslash survival and counts, ref pins, no hard-coded `Chapter~<digit>` and no `Problem~\ref{`, each with its own control);
  - applies the r1 per-file checks (unresolved refs, status vocabulary, labels, BOM, bare LF, non-ASCII, final-newline form);
  - asserts that appF POST r2 is byte-identical to r1 `ccbc82a1…`.
- The saved outputs are **`make178-r2.out`** and **`cert178-r2.out`**.

**Reproduction pack**, run from the repository root:
```
python proposals/178-ch01-ch04-appF-housekeeping/mkblocks_r2.py
python proposals/178-ch01-ch04-appF-housekeeping/make178_r2.py     # expect: MAKE178-R2 PASS
python scripts/payload_kit.py selftest                               # expect: SELFTEST PASS (23 positive controls fired; ...)
python scripts/payload_kit.py cert <scratch-outside-repo> \
  chapters/ch01-geometrogenesis.tex=proposals/178-ch01-ch04-appF-housekeeping/ch01-spliced-r2.tex \
  chapters/ch04-vierbein-emergence.tex=proposals/178-ch01-ch04-appF-housekeeping/ch04-spliced-r2.tex \
  chapters/appF-field-equation.tex=proposals/178-ch01-ch04-appF-housekeeping/appF-spliced-r2.tex \
  --probe "Einstein Gravity Plus Extra Stress Tensors" --probe "Problem B, Section" \
  --probe "Problem I (Section" --probe "only jointly with the matter and tensor stresses" \
  --probe "separately divergenceless" --probe "bear on pieces of it only conditionally" \
  --probe "without evaluating it" --probe "under the hypotheses of Theorem 11.1, only jointly"
```

**Expected invariant output**
- `VERBATIM review-r1 snippet == new_ch04_A_r2.tex: True (738 B / 738 B)`, `CTRL-FIRED verbatim`, `payload guards: CLEAN` ×7, `DEAD` 0, `ref pins: OK` ×7, and `eq:Tent-var definitions: [('chapters/ch11-conservation.tex', 66)]`.
- Per-edit sha1 of the CRLF blocks:

| edit | OLD sha1 | NEW sha1 | changed in r2 |
|---|---|---|---|
| ch04-A | `37e0042a…` | `f3d4e190180e3c7636f402bcd4f5d765ee2086bc` (750 B) | yes (r1 `263889e0…`) |
| ch01-E | `6c46aca0…` | `9363a32d…` | no |
| ch01-I | `1c1c9149…` | `0dc170d8…` | no |
| ch01-B | `d8270304…` | `5b7804098bf26541d9eb8751353015ab0b168105` (449 B) | yes (r1 `fea3afa8…`) |
| ch01-F | `de39c15f…` | `33b6350c…` | no |
| appF-C | `e52b8c0b…` | `0d5a2f22…` | no |
| appF-D | `00b6d7f7…` | `ba95ecaf…` | no |

- PRE and POST per file:

| file | PRE sha1 | PRE B | POST r2 sha1 | POST B | delta |
|---|---|---|---|---|---|
| ch01 | `d823e999acd49774a63a10a13f3e9eec7de5baac` | 16920 | `63b868f62589f9e3aa18c438d51494df3dc0074c` | 17296 | +376 |
| ch04 | `8c812aee6f8e70e9cdb58ece21240af65a2171e4` | 19570 | `c17edefd44ad2e8b07d4ac2388d3401071231411` | 19956 | +386 |
| appF | `1628b18ac23b1059d0539daef8734c987ef462aa` | 3211 | `ccbc82a191eb9d8798be13390f9cb631c7e58624` | 3333 | +122 (= r1) |

- Per file:
  - unresolved `\ref` 0 in both PRE and POST;
  - status vocabulary UNCHANGED (all zeros);
  - labels 22 / 35 / 6, unchanged;
  - BOM False and bare LF 0;
  - no final newline in either PRE or POST.
- `MAKE178-R2 PASS`.
- **CERT** (current tree; appH `5ad72b56…`, bib `1acf6e41…`):
  - `rc=[0, 0, 0, 0]`;
  - 0 undefined citations, 0 undefined references and 0 multiply defined;
  - bibtex `Warning--` 0;
  - `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`;
  - 507 pages, 3671657 bytes;
  - probes 3/1/1/1/1/1/1/1;
  - throwaway `git diff --check` rc=0, and its control FIRED;
  - scratch removed;
  - `CERT PASS`.

## Decisions Taken

- **Finding 1:** the gatekeeper snippet is adopted verbatim and not paraphrased, so the r2 re-check stays mechanical, as review-r1 allows.
- **Finding 2:** the optional change is adopted, as dispatched. Keeping both the inline "under the hypotheses of Theorem~\ref{thm:conservation}" and the trailing "(Theorem~\ref{thm:conservation})" would cite the same theorem twice in one relative clause. The parenthetical is dropped and one `\ref` is kept. Rejected: keeping the parenthetical and writing "under its hypotheses", because "its" would have no antecedent before the citation.
- **File name:** `new_ch01_B_r2.tex` rather than the dispatch's `new_ch01_E_r2.tex`, to keep the block letter of the edited span (see Changes from r1).
- **Unchanged r1 blocks** are consumed read-only under sha1 pins. They are not regenerated.

## Milestone assessment

As assessed in review-r1: M3 in kind (`PRIOR-CLAIM-ERROR`, the correction of "conserved extra tensor" and "divergenceless entanglement stress"). The correction is contained in this package, and no theorem, dependency or status changes. This is not a breakthrough.

## Status-label recommendation

Unchanged. The critical-path set per Chapter 17 and the problem-ledger appendix is A, B, C, D1, E, F, G-derived and N. B stays OPEN/CRITICAL PATH, F stays OPEN/CRITICAL PATH, and I stays OPEN/OPTIONAL.

## Author decision needed

None.

## Remaining open step

As in r1, these follow-ups are outside scope:
1. "Conserved extra tensor" or "divergenceless entanglement stress" in `appE-rar-bridge.tex` L16, `appJ-summary.tex` L118 and `ch18-epilogue.tex` L6.
2. `Problem~\ref{sec:status-I}` at 15 further sites.
3. Optionally, `\ref` for the remaining hard-coded chapter numbers in ch01 and appF.

## Special instructions for the gatekeeper

- r2 changes only `new_ch04_A` (your snippet, verbatim) and `new_ch01_B` (Finding 2). A mechanical re-check covers the following:
  - the VERBATIM comparison;
  - the r1→r2 stale controls;
  - the new `eq:Tent-var` pin and its single definition;
  - that appF POST is unchanged;
  - the certificate.
- Check that the ch01 sentence still asserts no non-conservation and cites `thm:conservation` once.
- `__pycache__/` is an import by-product and is not part of the package.
