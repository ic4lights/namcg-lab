VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: improving | OPEN: 0/0

## Verdict

All three round-1 findings are resolved and the F3 strengthening holds on the merits; the eleven manuscript edits are unchanged, correct, minimal and compile-verified, and two minor factual slips in the proposal's own round-2 prose (a mis-pointed review-line pointer at L1498 and a literally false "only mention of a raised index" at L551) must be corrected before the record is accurate.

## Source reading

**Digest + targeted reads. NOT a full scan.** No full scan is claimed or required: the package changes no definition, assumption, scope statement or status passage (verified below), and the author directive makes `dirty-chapters: yes` alone non-triggering, to be met by reading the affected passages directly - which I did. `scratch/digest.md` was not read and `make_digest.py --check` was not run.

Read in full by me: `CLAUDE.md`; `MILESTONE.md`; `proposals/353-.../review-r1.md` (18163 B); `proposals/353-.../proposal-r2.md` (113071 B, sha1 `56edd219...`, confirmed); `chapters/ch04-vierbein-emergence.tex` L1-L20 and L20-L160 plus a whole-file keyword scan; `frontmatter/notation.tex` (all 36 lines); the five `*.spliced.tex` files at every edited region; `chapters/ch17-agenda.tex` L18-L41 and L218-L234; `scripts/payload_kit.py` L340-L375 and L410-L425; `pins_353_r2.py` L95-L169; `patch_353_r2.py` L126-L131, L780-L820; `out-r2-patch.txt` (all 69 lines); `cert_353_r1.py` probe notes; targeted single-line reads in ch01, ch02, ch03, ch05, ch09, ch10, ch16, ch17, ch18, appH, README.md, reports/ledger.md, scratch/scan-3a/verify-pass5-major.md and proposals/180-.../review-r2.md. No unreadable files.

## Claim under review

Not a problem-ledger problem. A prior-claim-error accuracy defect in the *statement* of the composite metric and emergent vierbein. It bears on two critical-path problems, whose current statuses I re-derived and quote verbatim from the live working tree:

- **Problem A** - `chapters/appH-microscopic-proofs.tex` L16 - 'Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.' / L17 - 'Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item'. Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.
- **Problem C** - `chapters/appH-microscopic-proofs.tex` L8158 - 'Status: OPEN. Priority: CRITICAL PATH. Completion:' / L8159 - 'PROGRAMME CONDITIONAL. A scalar-tensor result is a reduced-scope'. Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL (reduced-scope).

Neither is closed, advanced or relabelled by this package. `chapters/ch17-agenda.tex` L28-L32 independently corroborates the package's premise: the book already closes the composite metric "as arguments from named hypotheses to named conclusions" from Repair II and already records that "The Repair~I formula of Definition~\ref{def:vierbein} is not a constructed frame (Problem~C)."

## Checks performed

**Reproduction pack - every step re-run by me, all pass.**

| step | command | my result |
|---|---|---|
| selftest | `python -I scripts/payload_kit.py selftest` | `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)` |
| 1 generator | `gen_payload_353_r1.py` (cap 280 s) | `GEN-353 OK`, rc=0, wall 0.3 s; five POST sha1s match the table and the shipped splices; `naive-leg 0` on all five; `ch04 untouched and re-pinned, sha1 8900666d5e0f` |
| 2 verify | `verify_353_r1.py` (cap 380 s) | `RESULT: ALL PASS - 175/175 citations OK, 4 citation controls fired, 9 PRE pins verified, 5 POST pins verified, 11 edits landed, 18 labels resolved, site census 11 (7 out + 4 in ch04)`, rc=0 |
| 2b census | `census_353_r2.py` (cap 280 s) | `CENSUS-353-R2 PASS - ... 0 unclassified ...; 0 commented use sites; 0 disagreements ...; 4 controls fired`, rc=0, wall 1.0 s |
| 3 audit r2 | `audit_353_r2.py` | `AUDIT-353-R2 PASS - 144/144 ...; 101 shorthand ...; 288 controls ... 0 spurious passes; ... census agreement cell-by-cell with 2 corruption controls; ...`, rc=0 |
| 3a audit r1 | `audit_353_r1.py` | `AUDIT-353 PASS - 79/79 ...; 86 shorthand ...; 158 controls ... 0 spurious passes`, rc=0 |
| 4 cert | `cert_353_r1.py` (cap 580 s) | `CERT-353 PASS`, rc=0, wall 20.5 s; `rc=[0,0,0,0]`; 0 undefined citations/references, 0 multiply defined, 0 bibtex `Warning--`; `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt`; 734 pages; 7/7 probes = 1; `git diff --check` rc=0 with the trailing-space control FIRED (rc=2) |

Step 5 (`diag_353_r1_probe.py`, ~5 GB) not run: optional and disclosed as such. No background work; nothing left running. My own step-4 run re-created `%TEMP%\namcg353-cert-r1` exactly as residual R10 predicts; I confirmed it held 0 entries and 0 files and removed it, and `%TEMP%\namcg353*` is now empty.

**Non-vacuity of the pack - checked, not assumed.**

- *Citations.* I wrote my own parser over `proposal-r2.md` (mandated form, path + `L<n>` + dash + single-quoted text, EOL-normalised line split) and re-tested every hit against the live bytes: **144 citations found, 144 OK, 0 BAD**, spread over 20 files (ch04 x67, ch17 x12, appH x10, ch10 x7, ch03/ch05 x6, review-r1 x5, notation x5, ...). This is an independent reproduction of the audit's count and verdict, not a re-run of its code.
- *Census.* I measured the five labels myself over all 34 `.tex` files under `chapters/`, `figs/`, `frontmatter/` with my own uncommenting and macro regex. Every figure below is mine, not the researcher's.
- *Audit pass (E).* Its input is the shipped `out-r2-census.txt`, not a live census. I re-ran the census and compared: all 19 key lines (five `raw = used + defined + unclassified` lines, the five comparison blocks, `disagreements: 0`, the `CENSUS-353-R2 PASS` line) are identical between my live run and the shipped capture. The coupling is therefore not stale here.
- *Controls.* All fired: 4 citation controls, the edit-landing positive control (both directions), the audit's 288 controls with 0 spurious passes plus its meta-control (`injected wrong citation rejected: True`), both pass-(E) corruption controls (`detected: True`), and the census's four (CTRL-A/B/C/D, the last on 170 file x label pairs).

**F1 - re-measured independently, and the corrected table is right.** My own counts, occurrences and distinct lines:

| label | uses (occ) | distinct lines | defined | commented | per file (occurrences) |
|---|---|---|---|---|---|
| `eq:vev-is-frame` | 24 | 22 | 1 | 0 | appH 16, ch04 3, ch09 2, ch10 2, ch16 1 |
| `eq:g-from-e` | 17 | 17 | 1 | 0 | appH 12, ch04 3, ch03 1, ch06 1 |
| `def:vierbein` | 8 | 8 | 1 | 0 | ch04 4, ch17 2, appH 1, ch09 1 |
| `ass:nondeg` | 42 | 35 | 1 | 0 | appH 24, ch04 7, ch17 6, ch10 2, ch16 2, ch07 1 |
| `eq:naive-vierbein` | 2 | 2 | 1 | 0 | ch04 2 |

Every cell of the corrected section 1(f) table matches. **`ch17` carries zero references to `eq:vev-is-frame` and zero to `eq:g-from-e`** (raw string count 0 in that file), so the spurious round-1 entries are gone. Raw-occurrence accounting closes with 0 unclassified under my own classifier (25 = 24+1, 18 = 17+1, 9 = 8+1, 43 = 42+1, 3 = 2+1) and 0 commented use sites. The refinement neither round stated before is **correct**: `eq:vev-is-frame` is 24 occurrences on 22 lines because appH L9340 and L9344 each carry two (I confirmed both carry exactly two and that they are the only two such lines), and `ass:nondeg` is 42 on 35 with appH carrying 24 on 17. The non-appH site lists (8, 5, 7, 18, 2) match my per-file counts, and the appH subtotal "16, 12, 1 and 24 occurrences over 14, 12, 1 and 17 lines" matches exactly. **F1 is resolved.**

**Payload unchanged - confirmed under both counting conventions.** The orchestrator's convention (character substring from the heading to the next heading) gives r1 offsets 31802-40821 and r2 offsets 49249-58268, both 9019 characters, both sha1 `e46310460db3694cad03888d8a2ce327b934b21a`. The researcher's convention (`pins_353_r2.py` L102-L109: heading *lines*, `"\n".join(...)`) gives 221 lines and sha1 `286a9cdfac4058b6d6c46d685c2129924aa4b7db` on both files. **Both reproduce; there is no discrepancy** - the two numbers differ only by convention (the joined-line form drops the trailing newline, so 221 lines versus 9019 characters). The orchestrator's note that a naive first-occurrence search yields a false 25-character span is right: `## Proposed changes` occurs 4 times as a substring in r2 (offsets 3188, 49249, 88036, 110768) and once as a heading line. The span is byte-identical, so no prose correction contaminated the accepted payload.

**Edits - minimal and exactly as specified.** Unified diffs PRE to POST over the five files give 2 + 3 + 1 + 1 + 1 = 8 hunks carrying exactly E1-E10 and nothing else. `\label` sets are identical in every file (ch01 22, ch02 46, ch03 38, fig02 0, notation 0); no label added or removed. Net +213 B. ch04 re-pinned untouched at `8900666d5e0f`. **No status, priority or completion text exists in any of the five files**: a scan for `Status:`, `Priority:`, `Completion:`, `PROGRAMME CONDITIONAL`, `CRITICAL PATH`, `OPTIONAL`, `REJECTED` returns 0 tokens across all five POST files. The package edits neither `chapters/appH-microscopic-proofs.tex` nor `reports/ledger.md`; the working-tree modifications to those two files and to `scripts/verify_pairs.py` are another chain's (the appH diff is the Moyal-composition/`1/L` unboundedness material, unrelated to this package).

**The two out-of-chapters files - the orchestrator's technical questions.**

- *In the compiled book:* yes for both. `namcg-book7.tex` L115 - '\include{frontmatter/notation}'; `chapters/ch01-geometrogenesis.tex` L249 - '  \input{figs/fig02-derivation-spine.tex}'. Both are git-tracked.
- *Covered by the certificate:* yes. `scripts/payload_kit.py` L360 copies `['chapters', 'bib', 'figs', 'frontmatter']` and L365-L367 asserts each replacement target exists in the copy before writing it; my run printed `CERT-IN figs/fig02-derivation-spine.tex sha1 dfb8c2f2b314` and `CERT-IN frontmatter/notation.tex sha1 731c5cf8e0bf`.
- *Evidence each is actually in the PDF:* front matter is **text-probe verified** - the probe 'condensate vacuum expectation value' is unique to `frontmatter/notation.tex` L14 in the whole repository (I grepped) and returns 1. fig02 is **build verified, not text-probe verified**: the cert carries no probe for it, and `cert_353_r1.py` L16-L21 explains why (pdftotext does not reliably recover tabular/tikz math). The build evidence is strong - ch01 is in the PDF (probe 'built from a non-degenerate condensate frame' = 1, which is E1's own text), ch01 L249 `\input`s fig02 inside a figure environment, and `pdflatex -halt-on-error` returned rc=0, which a missing or unread `\input` target would not survive. I state the weaker evidence class rather than upgrading it.
- *Corrections correct and minimal:* yes. E10 replaces one line, keeps two ampersands and one row terminator, keeps "Ch.~4" (ch04 L91 defines the frame), and is consistent with L14 (`v`, Ch.~3) and L19 (`g_{\mu\nu}`, Ch.~4); `frontmatter/notation.tex` L34-L36 do make the table "the default.", so the row is the book's default gloss. E9 replaces one line inside the tikz node, keeps the file's `$...$` convention, and `v` is in scope at fig02 L15 (`{$\langle\Phi\rangle=v\delta^I{}_A$};`).
- *Integrable exactly as specified:* yes. The nine PRE pins match the live working tree, the five POST hashes match the shipped splices, and the generator's own note about the appH pin applies: appH is pinned at the current working-tree state (`1886101 B / 12023 CRLF / 2facdcda...`), which still holds; if the other chain moves appH before integration that one pin line reports FAIL and must be re-pinned, while the seven appH citations are the real signal.

**The four failed `patch_353_r2.py` runs - disclosure honest, no artefact left.** The guard is placed at `patch_353_r2.py` L791-L796, before `out = "\n".join(lines)` and the `open(R2, "wb")` at L808-L809, so a guard failure cannot write. The disclosed mechanism is structurally corroborated: `section_bounds` (L126-L131) returns the next `## ` heading, and edits 9, 10a-c, 11a-d and 16 all land *inside* `## Verification scripts`, so a check bounded at `## Decisions Taken` would necessarily see a changed span and fire; the shipped script uses the correct bound. `out-r2-patch.txt` records runs 5, b, c, d and e all rc=0, ending at `proposal-r2.md after: 113071 B, 1514 lines, sha1 56edd2194a44018efb31bb52e87e6805fc3d389b` - the artefact actually under review. No `.bak`, `.orig`, `.tmp` or `__pycache__` exists in the folder, `proposal-r1.md` is still 82714 B / `8af502ba...`, and `git status` is unchanged by my runs.

**Right margin.** 0 Overfull \hbox above 2pt, max 0.245pt, on the patched tree. The single sub-threshold box is immaterial to the rule; the researcher's disclosure that it did not verify the box is pre-existing is honest and does not affect compliance.

**Not verified.** No literature is cited anywhere in the package, so `citecheck.py` has no input and nothing needed external checking. I mark that as "no citations to verify", not as verified literature.

## Findings

**F1 (round 1, MAJOR) - RESOLVED.** The section 1(f) per-file column is now measured and my independent measurement agrees with it cell by cell, including the two negatives and the occurrence/line refinement. Required action: none.

**F2 (round 1, MINOR) - RESOLVED.** R8 (L529) and D10 (L1306) now read "a different **equation**, not a different field", with the ch04 L37-to-L42 evidence at L533-L550 and the disposition unchanged. I verified the premise: `chapters/ch04-vierbein-emergence.tex` L37 - '\langle\Phi^I{}_A\rangle=v\,\delta^I{}_A.' feeds L39 - 'If this expectation value is independent of \(x\), then' into L42 - '\langle\partial_\mu\Phi^{IA}\rangle=0.', so ch04 does treat the two writings as one condensate. The added caveat at L551 is also correct in substance: a keyword scan of ch04 for `rais|lower|convention` returns exactly one line, L252 - 'index of \(\Theta\) is raised with the auxiliary metric.', so ch04 states no raise/lower convention. **But see N2 - the caveat's wording is literally false as written.**

**F3 (round 1, MINOR) - RESOLVED, and the new zero-tensor claim HOLDS.** This is the substantive question, so I state what ch04 actually says. L34-L38 set the constant vacuum; L39-L43 derive `\langle\partial_\mu\Phi^{IA}\rangle=0`; then L44 - 'The definition advertised in the source notes,' / L47 - '\mathcal{E}^A{}_{\mu I}(x)' / L48 - '\equiv' / L49 - '\langle\partial_\mu\Phi^{IA}(x)\rangle,' / L51 - 'then yields the zero tensor. A zero tensor is not a frame.' So ch04 L44-L51 does exactly what the proposal claims: it types the prescription with the third index kept, and states that the typed object evaluates to the zero tensor at the constant vacuum and is therefore not a frame. The proposal scopes the claim to the constant vacuum ("evaluates to the zero tensor at the constant vacuum"), which is the correct scope, and pairs it with the general statements at L131-L133 ("It is not a vierbein: it carries the extra index \(I\), and no Lorentz-equivariant linear contraction of it yields a vierbein fluctuation"). The `def:vierbein` typing at L122 is proportional to the same object (L126-L127: `v^{-1}\langle\partial_\mu\Phi^{IA}\rangle` at `\sigma=0`), so it vanishes under the same premise. **The researcher has not over-claimed in the opposite direction.** The rewording to "cannot be typed *as a vierbein*" is the smallest accurate form. Required action: none.

**N1 - MINOR - the round-2 re-check list mis-points the review lines.** Location: `proposal-r2.md` L1497-L1498 - 'that section (5)'s right-hand column really is / what `review-r1.md` L58, L67, L69 and L71 say.' Reason: those four lines are the F1/F2/F3/F4 finding *headers* (the ones `proposal-r2.md` L16-L19 correctly cites for the findings). The per-file figures that census section (5) compares against are at `review-r1.md` L60-L63 (prose) and L122-L125 (the corrected snippet) - which is exactly what `census_353_r2.py` L80/L85/L90/L95 records as its source strings, and which I confirmed by reading `review-r1.md`. The check the sentence asks for therefore cannot be performed at the lines it names. This is not caught by `audit_353_r2.py` because the form used is neither a full citation (no dash-quote) nor a `chNN L<n>` shorthand token. It is the same rule the proposal states at L1003-L1004 and the rule F1 was raised under. **Required action:** replace the four line numbers with `L60-L63 (prose) and L122-L125 (corrected snippet)`. I performed the intended check anyway: the right-hand column is what those lines say, and my independent census agrees with both.

**N2 - MINOR - "the only mention of a raised index in the chapter" is literally false.** Location: `proposal-r2.md` L551. Reason: ch04 contains many raised indices - L42 and L63 `\Phi^{IA}`, L71 `\partial_\mu\Phi^{IA}`, L85 `e^I{}_A`, L94 `\Phi^{A}{}_\mu`, L122 `\mathcal{E}^{A}{}_{\mu I}`. What is true, and what the sentence means, is that L252 is the only mention of the *operation* of raising an index. The caveat's conclusion is unaffected, but the sentence as written asserts something a reader can falsify in one grep, which is the defect class F1 was about. **Required action:** "the only mention of an index being raised in the chapter, L252, is about `\Theta` and the auxiliary metric".

**N3 - MINOR - disclosure.** `audit_353_r2.py` pass (E) compares the proposal's table against the *shipped* `out-r2-census.txt` rather than re-running the census. Harmless here (I re-ran it and all 19 key lines match), and the reproduction pack does order step 2b before step 3, but the pack should say that pass (E)'s right-hand input is a capture. No action required beyond a sentence.

**No blocking findings and no major findings.** The manuscript payload is correct as specified.

## Scope of what is established

- **Established (verified by me this round):** the five-label census and its per-file breakdown, with ch17 carrying no reference to `eq:vev-is-frame` or `eq:g-from-e`; that the section 1(f) table is now measured and correct; that the payload span is byte-identical between r1 and r2 under two independent conventions; that the eleven edits are minimal, land exactly where specified, add and remove no `\label`, and contain no status, priority or completion text; that `frontmatter/notation.tex` and `figs/fig02-derivation-spine.tex` are in the compiled book and are covered by the certificate; that the package compiles with 0 Overfull \hbox above 2pt; that ch04 L44-L51 shows the typed prescription evaluating to the zero tensor at the constant vacuum; that ch04 derives L42 from L37 and states no raise/lower convention; that the vanishing of the equivariant contraction `Hom(d\Omega, V \otimes V)` is recorded at appH L8367 and ch04 L143-L146 (I verified that identity representation-theoretically in round 1 and have not re-derived it); and that the four failed patch runs left no artefact.
- **Conditional / not derived here:** nothing. This package derives nothing and closes nothing. The Repair I obstruction is *relied on*, not re-derived - the proposal says so at L1440-L1442, and I confirm the reliance is disclosed rather than hidden.
- **Still OPEN:** Problems A and C keep their quoted statuses. The promotion of the constant vacuum to a spacetime-dependent profile remains posited, not derived (ch04 L395-L397); a corrected Repair I frame remains unresolved (ch04 L148-L149 - 'corrected Repair~I would need additional background tensors or an' / 'independent coframe, which is part of Problem~C.').

**Avenues that could still favour the infrared / full-GR derivation** (ranked, per the 2026-10-15 directive), unchanged from round 1 and not advanced by this package: (1) the Repair-I correction ch04 L148 says needs "additional background tensors or an independent coframe" - the upstream gating step for Problem C and the only route that would turn the abandoned prescription into a constructed frame; (2) discharging the posited spacetime-dependent profile in Repair II (ch04 L395-L397), which Problem A's dictionary consumes; (3) the bilocal composite-frame mechanism at `sec:status-C`, which "neither constructs the Repair~I linear map nor closes Problem~C or Problem~D". Within the exact hypotheses of this package, the one relaxation that would change its conclusion is the Repair-I obstruction itself: if a Lorentz-equivariant linear contraction of `d\Omega` into `V \otimes V` were ever constructed, "repair the typing" would become a live option and the leg could be kept. Nothing in this package or in ch04 L143-L146 supports that, and the proposal correctly does not claim one.

**Emergence:** preserved. `g_{\mu\nu}=\eta_{AB}e^A_\mu e^B_\nu` with `e^A_\mu` built from the condensate `Phi`; ch04, which owns the core definition, is never opened for writing; nothing makes the metric or spacetime fundamental.

## Recommended disposition

**Revise the two wordings, then integrate.** Integrate the eleven edits exactly as specified; they are correct, minimal, pinned and compile-verified. N1 and N2 are corrections to the proposal's own prose and need no new physics; neither touches the payload, so the integrator is not blocked by them on the manuscript side, but the record should be accurate before the package is closed.

**On the frontmatter/figs write scope - the technical facts, confirmed.** Both files are genuinely in the compiled book, both corrections are correct and minimal, the certificate copies and compiles `frontmatter/` and `figs/` and asserts each replacement target, and the package is integrable exactly as specified. Front matter is additionally text-probe verified; fig02 is build-verified rather than text-probe verified, for the pdftotext reason `cert_353_r1.py` records. **I am confirming technical facts only.** I do not bless the orchestrator's reading of `CLAUDE.md` hard rule 4, and the question of the integrator's write scope remains with the author as the orchestrator recorded it; my confirmation would survive a reversal of that reading only in the sense that the edits themselves are right, not that the scope rule permits them.

**Milestone M3.** `MILESTONE.md` trigger 3 - 'Finds that an **already merged or accepted claim is wrong** (error in a merged paragraph, a sign/factor error, a false implication)' - applies on the honest reading: `chapters/ch02-preliminaries.tex` L123-L124, `chapters/ch03-matrix-action.tex` L925-L926 and `frontmatter/notation.tex` L18 are merged paragraphs that attribute to Chapter 4 a definition Chapter 4 disowns, and the notation table sets the book's default gloss to an object ch04 L131 calls "not a vierbein". The counter-argument I recorded in round 1 still stands and the author may judge the item routine: this is a statement-level coherence correction in text no derivation consumes, arguably covered by "dimensional or sign corrections to non-load-bearing text". Triggers 1, 2, 4 and 5 do not apply; I verified that no status, priority or completion label is added, removed or changed anywhere in the package.

## Corrected snippet

No new physics and no new assumption is needed for either correction.

N1, `proposal-r2.md` L1496-L1498, replace the last sentence with:

```
   with the review line each came from. Re-run it and check `disagreements: 0`. Then check
   the one thing it cannot check for itself: that section (5)'s right-hand column really is
   what `review-r1.md` L60-L63 (prose) and L122-L125 (the corrected snippet) say.
```

N2, `proposal-r2.md` L551, replace the clause:

```
ch04 states no global raise/lower convention for `\Phi` before L42 - the only mention of an
index being raised in the chapter, L252, is about `\Theta` and the auxiliary metric - so the
claim above is about what ch04's own step does, not about a convention the manuscript states.
```

Relevant paths: `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/353-composite-metric-definition-coherence/proposal-r2.md`, `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/353-composite-metric-definition-coherence/review-r1.md`, `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/ch04-vierbein-emergence.tex`, `C:/Users/redgi/Projects/namcg-lab@gpu/frontmatter/notation.tex`, `C:/Users/redgi/Projects/namcg-lab@gpu/figs/fig02-derivation-spine.tex`, `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/ch17-agenda.tex`, `C:/Users/redgi/Projects/namcg-lab@gpu/scripts/payload_kit.py`.
