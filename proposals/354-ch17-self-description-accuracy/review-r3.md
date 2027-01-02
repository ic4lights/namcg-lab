VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: improving | OPEN: 0/0

## Verdict

Both required corrections are applied correctly, the payload is byte-identical to rounds 1 and 2 and I re-derived it from the live PRE this task, and the reproduction pack re-runs byte-for-byte - but round 3 introduces five record-accuracy defects of exactly the class this package exists to remove, the first of which is a fresh line mis-assignment and non-verbatim quotation inside the very section that records MINOR-R2-1's withdrawal, and the 38 KB reduction from round 2 drops about 21 KB of substantive argument prose without disclosure; none of the five gates integration of the payload.

## Source reading

**Digest + targeted reads. Not a full scan.** I did not read `scratch/digest.md`; per the standing note that `make_digest.py --check` is vacuous on this permanently-dirty tree I pinned by hash and re-measured every file I cite. `git status --porcelain` on this task shows `chapters/appH-microscopic-proofs.tex`, `reports/ledger.md` and `scripts/verify_pairs.py` modified and `chapters/ch17-agenda.tex` **not** modified, so ch17 is at its PRE pin, as the package claims. Per the 2026-10-15 directive I applied 3(d) as written by reading the affected passages directly rather than scanning.

Read in full by me this task: `CLAUDE.md`; `proposals/354-ch17-self-description-accuracy/proposal-r3.md` (all 686 lines); `payload_identity_354_r3.py` (all 18095 B, including the whole of Parts C and D); `output_payload_identity_354_r3.txt` (10666 B) and `output_payload_identity_354_r3_precheck.txt` (9325 B); `gen_354_r1.py` (proposal folder, 164 lines).

Read by targeted range or by machine scan: `review-r2.md` (L1, L7-L17, L79-L92, L108-L121); `proposal-r2.md` at every site r3 names plus exhaustive machine scans for every occurrence of the in-domain count; `chapters/appE-rar-bridge.tex` L4-L12, L158-L166, L174-L186, L241-L244; `chapters/ch17-agenda.tex` L573-L596 in **both** PRE and POST, and L800-L811; `chapters/appH-microscopic-proofs.tex` L11249-L11251, L11357-L11360; `chapters/appB-modular.tex` L5; the 12 `chapters/app[A-L]-*.tex` files for `\begin{assumption}`.

Pins re-measured on this task, all byte-identical to the package's: `chapters/ch17-agenda.tex` **40850 B, sha1 `6da033e1db39ac3b0a5363af4c6d7b52ae972359`**; `chapters/appE-rar-bridge.tex` **14068 B, sha1 `ceee49ea54a5cc038d3536a2a2865b48d99062c3`**; `chapters/appH-microscopic-proofs.tex` **1886101 B, sha1 `2facdcda4aeea6198a92bbae25f39228d3232d27`** (the POST-352 pin); `proposal-r1.md` 48384 B `0582f4e0...`; `proposal-r2.md` **77364 B, sha1 `974d4c79a3c135eba74169c00acf574d34f5c006`**; `review-r1.md` 32222 B `6d9c3cc9...`; `review-r2.md` 40252 B `964d3d4e...`; `proposal-r3.md` **38877 B, sha1 `b74edf103293f5d187e30ee64aa11e8f062bad40`**.

Not read: the remaining bulk of `chapters/appH-microscopic-proofs.tex`; `scratch/scan-3a/verify-pass5-major.md` (I rely on my r1 and r2 readings and attribute every figure to them); `reports/ledger.md` beyond what the package quotes. **I performed no full literal scan of the manifest and make no such claim.**

**On 3(b) - my r2 position stands, restated.** I do not require a fresh literal full scan for this verdict. (1) Round 3 changes no manuscript byte: ch17 is at its r1 PRE pin and the POST I re-derived is byte-identical to the saved candidate. (2) No definition, assumption, scope statement or status passage changes, so 3(c) is not triggered. (3) The milestone-bearing content is an exhaustive-scan claim, and I ran my own exhaustive scans over all 35 compiled files in r2 with predicates strictly broader than the proposal's; this task I re-ran the scan through the package's own script and confirmed 97/97. (4) A literal read of ~2.3 MB cannot complete inside the execution caps. **What I did not do and do not claim:** I did not read ~97% of appH linearly, did not read the digest, and did not re-run the compile certificate (see below). If the orchestrator requires literal 3(b) compliance before the milestone digest is written, that scan must be a separate capped pass and this verdict must not be read as discharging it.

## Claim under review

**What round 3 claims.** That it applies exactly the two corrections `review-r2.md` required - MINOR-R2-1 (withdraw the false claim that my appE L177-L178 cite was short; the clause is on L178) and MINOR-R2-2 (the "exactly 3" in-domain `2\pi` count is a PRE-state count; POST is 4, the relation count stays 1) - and that it changes no manuscript text, physics, assumption, definition or label, the payload being byte-identical to rounds 1 and 2.

**Original target.** Accuracy, not derivation. Two confirmed defects in `chapters/ch17-agenda.tex`, the chapter CLAUDE.md hard rule 1 names as controlling scope and status:

- **F-24** (ch17 PRE L580-L581): asserts a two-valued `c_\star` convention the manuscript does not contain. Verbatim PRE L580-L582 - 'and not from galaxy data. The values \(c_\star=1\) and' / '\(c_\star=1/(2\pi)\) both appear in this manuscript; neither is' / 'adopted, and a scaling'.
- **F-13** (ch17 PRE L808-L809): the unqualified universal "None of the appendices introduces a new physical hypothesis", false because appE introduces `ass:sqrt-mod` and says so about itself at appE L7-L10 - 'It replaces an' / 'unspecified \(\mu_{\mathrm{ent}}\) with a single modular' / 'conjecture whose failure would leave Appendix~\ref{app:empirical}'.

**Status.** Neither defect is a problem-ledger problem and neither is on the critical path. The nearest ledger entry is Problem H, quoted verbatim from `chapters/appH-microscopic-proofs.tex` L11249-L11251 on the live pin - 'Status: OPEN. Priority: OPTIONAL within the phenomenological scope.' / 'Completion: PROGRAMME CONDITIONAL. The modular derivation of the'. H is **OPEN**, priority **OPTIONAL within the phenomenological scope**, completion **PROGRAMME CONDITIONAL**; the qualifiers are part of the status and I do not normalise them. The governing labels are unchanged. The eight critical-path problems (A, B, C, D1, E, F, G-derived, N) are untouched, and I re-derived that list from CLAUDE.md hard rule 1 rather than inheriting it.

**Derivation status.** Neither correction is DERIVED or PROGRAMME-CONDITIONAL. This is a correction package. It advances, closes and narrows no problem and claims no derivation value.

## Checks performed

**Reproduction pack, run first, as required.** `python -I proposals/354-ch17-self-description-accuracy/payload_identity_354_r3.py` under a 280 s cap: exit 0, output **10666 B, sha1 `87f2275f6faf4ea97a8dcdb07285165969173cab` - byte-identical to the retained `output_payload_identity_354_r3.txt`**, valid UTF-8, 97 `[ok]` checks, `PAYLOAD IDENTITY FAILURES: 0` / `PASS`. All **23** expected invariant lines quoted in the pack at L470-L492 appear verbatim in my re-run; 0 missing. The claim at L674 that "the 97 checks still pass unchanged" is confirmed.

**Shared tooling.** `python scripts/payload_kit.py selftest` gives `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`. The kit is live, not a dead control.

**Positive control on Part D.** `output_payload_identity_354_r3_precheck.txt` (9325 B, sha1 `8bb046e6...`) shows `PAYLOAD IDENTITY FAILURES: 1` with the single failure `Part D did not run: proposal-r3.md missing`, and the script's Part D does read `proposal-r3.md` from disk and append to `FAIL` when it is absent. The control is live. The package's disclosure that this record is historical and not reproducible now is correct and I do not treat it as a defect.

**Payload identity, independently re-derived.** I recovered `OLD1`/`NEW1`/`OLD2`/`NEW2` from `gen_354_r1.py` myself and spliced them into the live PRE bytes: POST is **40957 B, sha1 `6437b15a88b238c3d1fd60528e7f54d7524be3c5`, delta +107 B**, and is **byte-identical to `ch17-spliced-r1.tex`**. `OLD1`/`OLD2` occur exactly once in PRE and are absent from POST; `NEW1`/`NEW2` occur once each.

**Citation pairing.** I tested every verbatim manuscript quotation in `proposal-r3.md` as an exact substring at the line named. 24 of 26 pass exactly; the 2 failures are the nits filed under MINOR-R3-1. All pass: appE L174, L176, L177, L178, L179, L180, L181, L185, L186, L242, L243, L244, L7-L10; appH L11249, L11250, L11357, L11358, L11360; ch17 L572, L580, L581, L810, L811; appB L5. The MINOR-R2-1 five-test table at L129-L135 reproduces exactly (clause True on L178, False on L177 and L179; 'The manuscript does' True on L177, False on L178).

**The appH L11357-L11358 citation the orchestrator asked about resolves.** On the live 1886101 B / `2facdcda...` pin, L11357 - 'weight from the microscopic theory. Fix the normalization relating' and L11358 - '\(g_s\) to \(\kappa_{\mathrm{IR}}\) independently of galaxy data.' Both are exact substrings at those lines, and the sentence they carry is the bounded target r3 states at L597-L601.

**MINOR-R2-2, re-measured by me.** PRE 244 `2\pi` lines / **3** in domain; POST 244 / **4**; set difference exactly `{('chapters/ch17-agenda.tex', 581)}` entering and `{}` leaving. Relation string `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)`: ch17 PRE 0, POST 1, derived from `OLD1` (0 occurrences) and `NEW1` (1). Numeric `c_\star` assignments: **PRE 2, POST 0**, so `NEW1`'s "no value of `c_\star` is fixed in the book" is true of the POST state. The new `\ref{app:rar-bridge}` resolves: the label is defined exactly once, at `chapters/appE-rar-bridge.tex` L2; ch17 `\ref{` count 95 to 96.

**POST reads correctly in situ.** I printed ch17 L573-L596 in both states. POST L579-L589 reads: 'with the order-one constant \(c_\star\) obtained from the calculation and not from galaxy data. Appendix~\ref{app:rar-bridge} states \(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\) and calls its order-one factor a working convention that it does not fix; no value of \(c_\star\) is fixed in the book, and a scaling \(\Delta k\propto\sqrt{g_{\mathrm{N}}/\kappa_{\mathrm{IR}}}\) alone does not fix \(c_\star\).' Grammatical, sourced to appE L179-L180 ('is a working convention of this assumption, not fixed here'), and it removes the false two-valued disclosure.

**Claim 10 re-run.** 12 appendix files; exactly one `\begin{assumption}` in any of them, at `chapters/appE-rar-bridge.tex` **L161** - '\begin{assumption}[Square-root modular response]'; the label `\label{ass:sqrt-mod}` is on **L162**.

**MINOR-R2-2 site enumeration, scanned independently.** Two broad predicates over all 1106 lines of `proposal-r2.md` (domain vocabulary plus a count of 3; and any "3 hits" / "exactly 3" / "CLASS C"). Results are under MINOR-R3-3.

**The 38 KB reduction, measured.** See MINOR-R3-5.

**Not verified by execution, and I do not claim it.** The compile certificate was not re-run in round 3 and I did not re-run it either: `scripts/payload_kit.py`'s `compile_cert` copies the tree out-of-repo and runs pdflatex three times plus bibtex under a 900 s per-step timeout, which cannot complete inside my execution cap, and it would overwrite the r1/r2 records. Its inputs are unchanged - PRE bytes and payload bytes both re-measured and re-derived byte-exact this task - and `output_cert_354_r1.txt` and `output_cert_354_r2.txt` are numerically identical, so the retained certificate (Overfull hbox total 1, above 2.0pt **0**, max 0.245pt, 734 pages) stands on **input identity, not on a fresh run**. Recorded as such. No BibTeX entry is added or changed, so `scripts/citecheck.py` is not applicable; no literature claim is made or relied on, and I checked no external record this task.

**Capped runs.** Every invocation on this task ran in the foreground under an explicit `timeout` of 200-280 s and completed. Nothing was truncated, dropped or left in the background; no background work is live.

## Findings

**MINOR-R3-1. Location:** `proposal-r3.md` L423-L425. **Finding:** r3 writes "and at `proposal-r2.md` L44 the clause "and one cited span is one line short" / "the '`\kappa_{\mathrm{IR}}` is unfixed' span is appE **L176-L179**, not L177-L178" is replaced by:". The second clause is at r2 L44 and is accurate. **The first is not at L44.** `proposal-r2.md` contains the string "one line short" at exactly one line, **L214**, inside the "Response to review-r1" table, where it reads - 'and that one cited span is one line short; both are recorded as refinements, not as grounds to soften the correction.' r3's quotation drops "that" and is therefore not an exact substring of L214 either. **Reason:** this is the same defect as MINOR-R2-1 - a line number attached to text that is not on that line, offered inside quotation marks as verbatim - and it appears in the section whose sole purpose is to record the withdrawal of MINOR-R2-1. A package commissioned to remove statements about the manuscript's own contents that the contents do not support cannot carry a new instance in its own correction record. **Required action:** name **L214** for the first clause and **L44** for the second, and quote L214 exactly. No manuscript change, no new physics, no new assumption. **This does not gate integration of the payload.**

**MINOR-R3-2. Location:** `proposal-r3.md` L278-L282, repeated at L454. **Finding:** two inaccuracies in the description of Part D, in the section titled "Payload identity (the hard constraint, measured)". (i) "Part D pairs the six fenced `latex` blocks of `proposal-r1.md`, `proposal-r2.md` and `proposal-r3.md`" - `proposal-r3.md` carries **eight** such blocks, not six. The script's own output prints "proposal-r3.md fenced latex blocks: 8"; r1 and r2 each carry 6, and r3 repeats all four Change blocks under "The correction" where round 1 repeated only two (r1's six are 4 under the Change headings and 2 under "The correction"). (ii) "requires each r1 pair to occur in r3 with **equal multiplicity**" - the code asserts `chk(got >= need, ...)`, a coverage lower bound, not equality; L454 repeats "the six fenced blocks of r1, r2 and r3". The measured per-pair multiplicities happen to be 1 for 1 in all six pairs, so **no result changes**, but the sentence describes a check the script does not perform. **Reason:** the payload identity claim is the load-bearing claim of the package and its description must match the code that measures it. **Required action:** state 6 / 6 / 8, and describe the assertion as a lower bound with the measured multiplicities noted, or add the equality assertion to the script and re-run. **This does not gate integration of the payload.**

**MINOR-R3-3. Location:** `proposal-r3.md` L431-L433 and L528-L534 (Decision 2). **Finding:** Decision 2 scopes the unscoped count at r2 L47-L52, L330-L334, L543, L558, L683, L766-L772, L777 and L1073 and says it scoped "all of them". My two independent scans find **two further r2 sites carrying the same unscoped in-domain count** that are not in the list: **L682** - 'SCAN 4 every `2\pi` line with `g_s` or `\kappa_IR` (3 hits)' - and **L762-L763** - '`hits: 3` (SCAN 4)'. SCAN 4 *is* the in-domain predicate, so both state the PRE count without the PRE/POST scoping. (r2 L288's "3 of the 8" and L681's "3 lines of context each" are different quantities and are not instances; I checked.) **Reason:** Decision 2's own stated rationale is that "leaving six more instances unscoped would reproduce it". Two are left. **Required action:** add L682 and L762-L763 to the site list at L432 and to Decision 2. **This does not gate integration of the payload.**

**MINOR-R3-4. Location:** package-wide; most consequentially `proposal-r3.md` L60-L62, L363, L590-L592. **Finding:** the F-24 edit replaces **three** source lines with **four**, so every ch17 line from L583 onward shifts by **+1** in POST; the F-13 edit is line-count neutral. I verified this on the re-derived POST: PRE L588 'Assumption~\ref{ass:sqrt-mod}.' is POST **L589**, and the norm rule PRE L810-L811 is POST **L811-L812**. r3's ch17 cites at L572, L577, L580-L581 are unaffected; those at L592-L596, L804-L805, L808-L809 and L810-L811 are PRE-state and become off by one after integration, and r3 nowhere says so at the sites a future agent will re-anchor on. **Reason:** this is precisely the failure mode MINOR-R2-2 was filed for, in my own r2 words at `review-r2.md` L86 - "a future agent re-running the scan post-integration will find 4 against a record saying 3, and will read the record as false". Applying one standard to F-24 and F-13 inside one chapter is what I required in r2; applying one standard to PRE and POST line numbers is the same requirement. **Required action:** one scoping sentence (text under "Corrected snippet"). No manuscript change. **This does not gate integration of the payload.**

**MINOR-R3-5. Location:** `proposal-r3.md` L3-L8 (the header), and the file as a whole. **Finding:** the reduction from round 2 is **not** explained, and the orchestrator's hypothesis that it is "embedded verification output replaced by references to the scripts and their preserved `.out` files" is **only about 40% true**. Measured: r2 77364 B to r3 38877 B, **-38487 B** (-38403 characters of text). By category, fenced `latex` bytes **rose** 2020 to 2782, table bytes fell 11470 to 4185 (60 rows to 30), prose fell 63749 to 31869. By section, 13 r2 sections are absent from r3 totalling **36900** characters, 6 new r3 sections add **14531**, and 16 shared sections shrink by **16034**. Of the 36900 dropped, **about 14900 characters are mechanical** and are replaced by references to preserved artefacts - "Round 2 script table" (6591), "Reproduction pack - round 2" (6403), "Round 1 scripts, carried" (1087), "Round 2 additions to the folder" (834) - which is the part the orchestrator's hypothesis covers. **About 21200 characters are substantive argument prose, not verification output**: "Measurement 3, narrowed" (5723), "F-13 severity: I withdraw my MINOR and file MAJOR" (4730), "MAJOR-1: I verified the six sites" (2731), "Avenues that could still favour the infrared / full-GR derivation, ranked" (2291), "Response to review-r1" (2122), "My scan finds more than six sites" (1760), "Comparison with the original target" (1324), "F-24 is unchanged, and here is why MAJOR-1 cannot touch it" (543). A further 16034 characters of shrinkage occurred inside retained sections, largest in "Decisions Taken" (-3740), "Result" (-2434), "Change 1" (-1898), "The correction" (-1805), "Claim classification" (-1521), "Source reading" (-1351), "Milestone assessment" (-1028). **I state plainly: substance was dropped and the proposal does not disclose it.** **But nothing load-bearing is lost**, for three reasons I checked rather than assumed: (a) `proposal-r2.md` survives byte-identical at the sha1 r3 itself pins at L11, so the dropped text is preserved in the folder and reachable; (b) the two dropped sections carrying the ranked-avenues and target-comparison content survive in condensed form inside r3, at L617-L623 and L54-L79; (c) every claim in r3's 13-row classification table is supported either by a check that exists in r3's own re-runnable script and retained record - which I re-ran to 97/97 - or by an explicit "carried from r2" marking (claims 9, 10, 11). **Required action:** one sentence at L3-L8 disclosing that round 3 condenses round 2 and naming `proposal-r2.md` as the preserved source of the dropped argument. **This does not gate integration of the payload.**

**Two nits, to be fixed with MINOR-R3-1, no separate weight.** (i) L88 "Read in full on this task: `review-r2.md` (166 lines)" - the file is **165** newline-terminated lines (40252 B, 165 newline bytes, ends with a newline). (ii) L312 claim 10 cites "(`chapters/appE-rar-bridge.tex` L7-L10, L161)" for `ass:sqrt-mod` and the only `\begin{assumption}`: L161 is the `\begin{assumption}` line; the label is on **L162**. Cite L161-L162.

**No blocking findings. No major findings.** The two manuscript corrections are correct, minimal, sourced, and byte-identical to the payload I re-derived independently.

## Scope of what is established

**Proved this task, by my own measurement rather than relayed:**

1. The payload is unchanged across rounds 1, 2 and 3. POST re-derived from the live PRE by slicing at the recorded offsets (OLD1 at byte 28921, 26 bytes into L580; OLD2 at byte 40679, 40 bytes into L808) is byte-identical to `ch17-spliced-r1.tex`: 40957 B, sha1 `6437b15a88b238c3d1fd60528e7f54d7524be3c5`, +107 B.
2. The in-domain `2\pi` count is **3 in PRE and 4 in POST** over the 35-file compiled set, total 244 in both, the only line entering being ch17 POST L581 and none leaving. **This is a PRE/POST-scoped statement now, and it is the corrected form of the r2 claim.**
3. The relation count is **1 in both states**. The fourth POST line is a fourth *statement* of `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)`, attributed to appE and calling its order-one factor a convention appE does not fix. Derived, not fitted: `OLD1` carries 0 occurrences of the relation string and `NEW1` exactly 1.
4. Numeric `c_\star` assignments go **2 in PRE, 0 in POST**, so the corrected sentence's "no value of `c_\star` is fixed in the book" is true of the POST state. The new `\ref{app:rar-bridge}` resolves to a label defined exactly once, at `chapters/appE-rar-bridge.tex` L2.
5. MINOR-R2-1 is correctly applied: the clause 'not supply a specific boundary geometry from which it is defined,' is on appE **L178** and not on L177, L179 or L180; 'The manuscript does' closes L177; so my r1 span L177-L178 already carried the whole clause and the round 2 "correction" of it was false. The withdrawal at r3 L27-L37, L114-L186 and L407-L429 states this plainly and correctly. **The r3 sentence that records that withdrawal is itself inaccurate - MINOR-R3-1.**
6. MINOR-R2-2 is substantially applied: the count is restated with PRE and POST values and the reason the relation count is unchanged, at r3 L188-L256. **The site enumeration is incomplete by two - MINOR-R3-3.**
7. The reproduction pack re-runs byte-identically (10666 B, `87f2275f...`, 97 checks, 0 failures, all 23 quoted invariants present), the Part D positive control is live, and `payload_kit.py selftest` passes with 23 positive controls.

**Conditional, and recorded as conditional by the package itself:**

8. Claim 11 - that "None of the appendices named above introduces a new physical hypothesis" is true - is **Conditional** on the appD scan, which is weaker than the other three self-descriptions because appD carries no self-description sentence. Acceptable for a 12-byte restrictor; not a proof about appD's contents. Unchanged from r2.
9. Claim 13, the F-13 severity label MAJOR, is **judgement**, settled in r2 by my concession of reason (iii) and not reopened here. It is a record label on a pass-5 finding, not a manuscript status.

**Not established, and correctly left open:**

10. **The residual F-13 tension (MAJOR), the substantive residue of this package.** ch17's own rule at PRE L810-L811 - 'do so, the hypothesis belongs in the main text or it does not' / 'belong in the book.' - says a new physical hypothesis in an appendix belongs in the main text. `ass:sqrt-mod` is in appE. This package scopes the descriptive claim so the chapter no longer denies it; it does **not** resolve whether the assumption should move, be re-scoped, or stay. **DERIVED: no. PROGRAMME-CONDITIONAL: no. Still OPEN.**
11. Whether `ass:sqrt-mod` belongs in the main text under ch17's own rule. Explicitly out of scope. **OPEN.**
12. appD's missing self-description; the ch17 L804-L805 appB chapter-range incompleteness against `appB` L5 - 'Chapters~6, 11, and~12.'; the three unbundled ch17 MINORs F-04, F-15, F-46. All disclosed, none acted on. **OPEN.**
13. **Nothing in this package advances, closes or narrows any problem.** Problem H remains 'Status: OPEN. Priority: OPTIONAL within the phenomenological scope.' / 'Completion: PROGRAMME CONDITIONAL.' (`appH` L11249-L11251, verbatim, qualifiers intact). The eight critical-path problems are untouched. **No label change is proposed and none was made**, so no `LABEL-CHANGE-PROPOSED` flag and no author decision on status arises.
14. **Forward-looking, for the integrator, not a defect in r3:** after integration every ch17 line from L583 onward shifts by +1. Any manuscript passage or record cite to ch17 L583+ recorded in the PRE state - including the F-13 propagation line PRE L588 and the norm rule PRE L810-L811 - must be re-anchored on the POST line. r3's PRE-state convention is correct for a PRE-state document; it is the *unmarked* convention that MINOR-R3-4 asks to be fixed.

**Avenues that could still favour the infrared / full-GR derivation, ranked** (per the 2026-10-15 directive; none originates here, and I originate none):

- **(1, most promising, positive-aimed)** Settle whether `ass:sqrt-mod` moves to the main text, is restated in ch17, or stays in appE under an explicit scope qualifier. This is the only relaxation r3's own residue names, it is ranked first by both the researcher and me, and it is bounded: supply a boundary geometry that defines `\(\kappa_{\mathrm{IR}}\)`, or fix the `g_s`-to-`\kappa_IR` normalization independently of galaxy data - the target statement at `chapters/appH-microscopic-proofs.tex` L11357-L11358, which I verified resolves on the live pin. It is a **target statement, not a derivation**.
- **(2, upstream and gating, positive-aimed)** Problem B, fixed-volume stationarity. Per CLAUDE.md's derivation-first priority, attack the gating problem before running further edges on dependent ones. Nothing in this package touches it.
- **(3, the missing step itself)** Problem H's regulated modular operator and spectral weight.
- **(4, lowest, no-go-shaped, not proposed)** Extending the `g_s`/`\kappa_IR` classification to a wider class of backgrounds, whose only plausible outcome is the same classification in a further named class.
- **Within the core, a second relaxation the residue suggests but r3 does not rank:** an explicit scope qualifier on `ass:sqrt-mod` inside appE would dissolve the F-13 residual without moving the assumption or changing any status. That is a core-definition change, must keep spacetime emergent, and belongs to the fundamentality agent, not to this package. I note it because MINOR-R3-4's line shift and the F-13 residual both live in the same ch17 paragraph and any future edit there should be scoped once.
- **No relaxation is available inside the `2\pi` / `c_\star` record itself:** the scan is exhaustive over 35 compiled files, the relation count is 1 in both states, and the POST count of 4 is fully accounted for by the payload.

## Recommended disposition

**Integrate the two manuscript edits as written.** The payload is cleared: unchanged from rounds 1 and 2, re-derived byte-exactly from the live PRE this task, POST coherent in situ, the new reference resolving, no status, priority, completion, criterion, assumption, definition or label token touched, and the only token-count change `\ref{` 95 to 96.

**Apply the five record corrections to `proposal-r3.md` before the package is closed in the ledger.** All five are record-only, none touches a manuscript byte, none introduces physics or an assumption, and **none gates the integration above**. Do not edit `proposal-r1.md` or `proposal-r2.md`; they are reviewed artefacts pinned by sha1 in r3's own header.

**Do not re-run the certificate on the strength of this review.** Its inputs are unchanged and the retained record stands on input identity; a re-run is only warranted if a manuscript byte changes.

## Corrected snippet

No new physics and no new assumption in any of these. Each is a replacement of existing round 3 text.

**MINOR-R3-1 - replace `proposal-r3.md` L423-L425.**

```
and at `proposal-r2.md` **L214** the clause "and that one cited span is one
line short", and at **L44** the clause
'"`\kappa_{\mathrm{IR}}` is unfixed" span is appE **L176-L179**, not
L177-L178', are replaced by:
```

**MINOR-R3-2 - replace `proposal-r3.md` L278-L282.**

```
4. **The displayed blocks in this file are byte-identical to r1's and r2's.**
   `proposal-r1.md` and `proposal-r2.md` each carry **six** fenced `latex`
   blocks; `proposal-r3.md` carries **eight**, because it repeats all four
   Change blocks under "The correction" where round 1 repeated two. Part D
   asserts that the r1 and r2 multisets of (nearest preceding heading, block
   sha1) are equal, then requires each r1 pair to occur in r3 **at least as
   many times** as in r1 (the assertion is a lower bound; the measured
   multiplicity is 1 for 1 in all six pairs), and finally requires every r1
   block to appear **byte-identical** in r3.
```

and at L454, "Part D: the six fenced blocks of r1, r2 and r3 paired by (heading, sha1) and compared byte-for-byte" becomes "Part D: the six fenced blocks of r1 and r2, and the eight of r3, paired by (heading, sha1), the r1 pairs required to occur in r3 at multiplicity at least that of r1, and compared byte-for-byte".

**MINOR-R3-3 - at `proposal-r3.md` L432**, add the two sites: the list becomes "(`proposal-r2.md` L47-L52, L330-L334, L543, L558, L682-L683, L762-L772, L777, L1073)", and Decision 2 at L530 becomes "I found the same unscoped count at L558, L682-L683, L762-L772, L777 and L1073 as well, and I scope all of them."

**MINOR-R3-4 - insert after `proposal-r3.md` L19.**

```
**Line-number convention.** Every `chapters/ch17-agenda.tex` line number in
this package is **PRE-state**. The F-24 edit replaces three source lines with
four, so ch17 cites at L583 and later shift by **+1** in POST (the
`ass:sqrt-mod` propagation line moves from L588 to L589, the norm rule
L810-L811 to L811-L812); the F-13 edit is line-count neutral. `appE` and
`appH` line numbers are unaffected.
```

**MINOR-R3-5 - insert after `proposal-r3.md` L8.**

```
**Round 3 condenses round 2.** `proposal-r3.md` is 38877 B against
`proposal-r2.md` at 77364 B. The reduction is not only verification output:
about 14.9 KB of round 2's script tables and reproduction pack are replaced by
references to the scripts and their preserved `.out` files, and about 21.2 KB
of round 2's argumentative prose - the narrowed Measurement 3, the F-13
severity reasoning, the six-site verification, the ranked avenues and the
response to review-r1 - is condensed away. None of it is withdrawn and none of
it is load-bearing for a claim below, but `proposal-r2.md`
(**77364 B, sha1 `974d4c79a3c135eba74169c00acf574d34f5c006`**) survives
byte-identical and is the source of record for the dropped argument.
```

**The two nits.** At L88, "166 lines" becomes "**165 lines**". At L312, "(`chapters/appE-rar-bridge.tex` L7-L10, L161)" becomes "(`chapters/appE-rar-bridge.tex` L7-L10, L161-L162)".


---

## Addendum A1 - payload acceptance, appended after the r3 verdict

The verdict line at the top of this file is **unchanged** and still reads `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: improving | OPEN: 0/0`. Nothing above is retracted, and none of the five MINORs is softened or withdrawn by this addendum.

**Question put to me.** Whether the two-edit manuscript payload in `chapters/ch17-agenda.tex` - the F-24 clause replacement and the F-13 restrictor, together +107 bytes, spliced candidate **40957 bytes, sha1 `6437b15a88b238c3d1fd60528e7f54d7524be3c5`** - is accepted for integration exactly as written, independent of the five MINOR findings on `proposal-r3.md`.

**Answer: YES. I accept that payload for integration exactly as written.** This is the same disposition my r3 "Recommended disposition" already stated; the addendum makes it explicit and scopes it, so that the verdict string and the disposition are not left pointing in different directions.

**What the acceptance covers, by identity rather than by description.**

1. PRE pin. `chapters/ch17-agenda.tex` re-measured on this task at **40850 B, sha1 `6da033e1db39ac3b0a5363af4c6d7b52ae972359`**, 810 CRLF, 0 bare LF, and **not modified in the working tree**, so the package splices into the state it claims.
2. Anchors. `OLD1` occurs **exactly once**, at byte **28921**, 26 bytes into source line 580. `OLD2` occurs **exactly once**, at byte **40679**, 40 bytes into source line 808. The two edits are disjoint and ordered.
3. Splice. Recovering `OLD1`/`NEW1`/`OLD2`/`NEW2` from `gen_354_r1.py` myself and splicing into the live PRE bytes gives **40957 B, sha1 `6437b15a88b238c3d1fd60528e7f54d7524be3c5`, delta +107 B**, 0 bare LF, no BOM, **byte-identical to `ch17-spliced-r1.tex`**. `OLD1` and `OLD2` are absent from POST; `NEW1` and `NEW2` occur once each.
4. Token movement. Measured by me: the only token that moves is `\ref{`, **95 to 96**. The wider census (`OPEN` 16/16, `CRITICAL PATH` 11/11, `PROGRAMME CONDITIONAL` 2/2, `Status:` 0/0, `Priority:` 0/0, `Completion:` 0/0, `assumption` 15/15, `hypothesis` 3/3, `criterion` 6/6, `scope` 24/24, `\label` 18/18, `eq:gap-H` byte-identical at 155 B sha1 `9f13fe9fe8109240e7bc98da548175d2c3c7fe42`, `NEW2 - OLD2 = 12 B`) is from Part A of `payload_identity_354_r3.py`, which I **re-ran** this task: exit 0, output byte-identical to the retained record, 97 of 97 checks, 0 failures.
5. The new reference resolves. `\ref{app:rar-bridge}` points to a label defined **exactly once**, at `chapters/appE-rar-bridge.tex` L2.
6. The POST paragraph reads. I printed ch17 L573-L596 in both states. POST L579-L589 is grammatical, is sourced to appE L179-L180 ('is a working convention of this assumption, not fixed here'), and removes the false two-valued `c_\star` disclosure.
7. The corrected assertion is true of POST. Numeric `c_\star` assignments go **2 in PRE, 0 in POST**, measured by me, so "no value of `c_\star` is fixed in the book" holds after the splice. The in-domain `2\pi` count is **3 in PRE and 4 in POST**, total 244 in both, the only line entering being ch17 POST L581, and the relation count is **1 in both states**.
8. No label, scope or core token is touched, no status, priority or completion classification changes, and nothing here proposes otherwise. Spacetime and the metric remain emergent throughout.

**One operational instruction, which follows from MINOR-R3-4 and is not a new finding.** Anchor on **bytes and offsets, not on line numbers**. The F-24 edit replaces three source lines with four, so after integration every ch17 line from L583 onward shifts by **+1**: the `ass:sqrt-mod` propagation line PRE L588 becomes POST **L589**, and the norm rule PRE L810-L811 becomes POST **L811-L812**. The F-13 edit is line-count neutral. A search by PRE line number is not equivalent to the byte splice, and any record cite to ch17 L583 or later written in the PRE state must be re-anchored on the POST line. This is an instruction about anchoring; it is not a defect in the payload and it does not qualify the acceptance above.

**What the acceptance does NOT cover.**

- The **five MINOR findings on `proposal-r3.md` remain open** as record findings. They do not gate this integration, and the package-level verdict is unchanged because `proposal-r3.md`'s record text is not yet clean.
- **The compile certificate was not re-run**, by the package or by me. I accept it on **input identity, not on a fresh run**: its inputs are the PRE bytes and the payload bytes, both of which I re-measured and re-derived byte-exact this task, and `output_cert_354_r1.txt` and `output_cert_354_r2.txt` are numerically identical (Overfull hbox total 1, above 2.0pt **0**, max 0.245pt, 734 pages). A re-run is warranted only if a manuscript byte changes.
- **Claim 11 stays Conditional.** That "None of the appendices named above introduces a new physical hypothesis" is true for appD rests on a scan, not on a self-description, and is weaker than the other three appendices. I accept the 12-byte restrictor on that basis; I do not upgrade it to a proof.
- The acceptance is to **these two byte edits at this pin**. It is not an acceptance of `proposal-r3.md`'s record text, and it does not extend to any future edit of ch17 L580-L582 or L808-L809.

**No status, priority or completion label is changed by this addendum.** Problem H remains, verbatim from `chapters/appH-microscopic-proofs.tex` L11249-L11251 on the live pin - 'Status: OPEN. Priority: OPTIONAL within the phenomenological scope.' / 'Completion: PROGRAMME CONDITIONAL. The modular derivation of the'.
