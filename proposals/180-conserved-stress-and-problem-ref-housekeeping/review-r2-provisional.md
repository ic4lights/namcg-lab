VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: improving | OPEN: 1/0

## Verdict
The r2 package is correct and reproduces byte for byte. S4 matches my r1 snippet exactly, the adopted Finding-3 wording is accurate, and the full-book certificate over the current tree is clean. The only thing still open is the procedural ordinal-103 full scan (r1 Finding 2), which is being done in split slices. If the slices report no contradiction with this package, this verdict becomes `ACCEPT`.

## Source reading
- **Mode.** Digest + targeted reads. **This is not a full scan.** The protocol 3(a) scan for ordinal 103 is being done separately in split slices and is still pending.
- **Read for r2, working tree and POST files:**
  - all of `review-r1.md`, `proposal-r2.md` and the JOURNAL r2 section;
  - ch13 POST r2 L318-352 (end of the preceding section, all of `sec:ch13-not`, start of `sec:ch13-match`);
  - ch11 L112-140 (`thm:conservation`, `eq:cons-thm`, and L137 "Separate conservation of any one summand is not implied.");
  - `make180-r2.out` and `cert180-r2.out`.
- **Carried from r1 (verified then, unchanged inputs):** the S1-S3 and P01-P15 context reads.
- **Digest.** Not relied on. The working tree is dirty by design: items 176 and 178 are uncommitted in appF, appH, ch01, ch04 and bib. None of the 11 PRE files is among the dirty files (`git status` confirms). No file was unreadable.

## Claim under review
The claim is the same as r1, plus S4.
- **S4, first half.** ch13 PRE L338-339 "NAMCG obtains an extra conserved tensor from entanglement" claims the entanglement tensor is conserved on its own. It is reworded to joint conservation with a citation of `thm:conservation`.
- **S4, second half (r1 Finding 3, adopted).** ch13 PRE L344-345 "a non-conserved extra density" becomes "an extra density outside a conserved total stress".
- **Unchanged from r1:** S1-S3 (appE, appJ, ch18) and the 15 `Problem~\ref{sec:status-I}` reference fixes.
- **Target.**
  - The frontier housekeeping edges `CORR.appE-appJ-ch18-conserved-extra-stress` (now also covering ch13) and `CORR.status-I-ref-sites`.
  - Problem I, verbatim from the ledger: "Status: OPEN. Priority: OPTIONAL falsifiable phenomenological extension; prerequisite only if drag is claimed as derived or predicted. Completion: PROGRAMME CONDITIONAL." It is not touched.
  - No critical-path problem is targeted or relabelled. Per the current Chapter 17 criterion these are A, B, C, D1, E, F, G-derived and N.

## Checks performed
1. **ch13 r1→r2 diff (direct).**
   - `diff` of the r1 and r2 spliced files shows exactly two hunks: `338,339c338,340` and `344,345c345,346`. Nothing else changes, and every changed line ends in CRLF (`cat -A`).
   - PRE→POST r2 shows those two hunks plus the r1 P09 line (PRE L408→POST L409).
   - **S4 lines 1-3** equal the r1 corrected snippet character for character, in CRLF:
     - "acceleration scale \(a_0\). NAMCG obtains an extra tensor from";
     - "entanglement, conserved only jointly with the matter and tensor";
     - "stresses (Theorem~\ref{thm:conservation}). If \(\mu_{\mathrm{ent}}\) happens to".
   - **The other 10 POST files** are the r1 spliced files. I re-hashed all of them, and they equal the r1 pins I verified in review-r1. `make180_r2` step 8 also asserts that they are byte-identical, and its mutation control fires.
2. **Finding-3 wording in context (direct).**
   - `eq:cons-thm` asserts \(\nabla^\mu(T^{\rm matter}+T^{\rm tensor}+\Tent)_{\mu\nu}=0\) under the theorem's three hypotheses, and L137 excludes separate conservation.
   - The ch13 sentence names fit ingredients that "would not support the framework". The framework licenses an extra stress that is a summand of the jointly conserved total. A density that is not part of such a total is therefore exactly what is excluded.
   - "outside a conserved total stress" states that requirement and nothing more. It does not demand \(\nabla^\mu\Tent_{\mu\nu}=0\), and it does not claim conservation unconditionally, because S4 cites the theorem, and its hypotheses, two lines earlier.
   - The MOND contrast in the preceding paragraph (MOND modifies inertia or the field equation at fixed \(a_0\), while NAMCG adds a stress) survives intact.
3. **Pins (direct).**
   - I re-hashed all 11 PRE files over the live tree, and they equal the pins. ch13 is `f305038a11bd66ccca103867375ad4567e5f5e04` / 17258.
   - ch13 POST r2 is `3995a0adb2ad1fd4e9e244a2caab2da9d738ed60` / 17374.
   - Encoding of ch13 r2: no BOM, 0 non-ASCII bytes, 0 bare LF, 0 lone CR, 0 control bytes.
   - Script hashes match the journal: `edit180_r2.py` 47d507ba…, `make180_r2.py` 6d6ccaec…. The r1 scripts are unchanged (a1f5666c…, edb18773…).
4. **Reproduction pack, run in an out-of-repo mirror (direct).** Mirror: `C:\Users\redgi\AppData\Local\Temp\claude\e183f96696156b12\9cd9332b-cbe9-4fa7-8f0d-ee67449c893c\scratchpad\m180r2gk`.
   - `payload_kit.py selftest`: SELFTEST PASS, 23 controls.
   - `make180_r2.py`:
     - rc 0, `MAKE180-R2 PASS`;
     - 375 `CTRL-FIRED`, 0 `DEAD`, 19 `payload guards: CLEAN`;
     - S4 `\ref` delta +1 OK, and the eaten-backslash control fired;
     - both S4 probes PRE 0 / POST 1;
     - ch13 changed PRE line ranges (338,339), (344,345), (408,408);
     - every status-vocabulary line `UNCHANGED`.
   - The output matches `make180-r2.out` exactly (`diff -w`). The regenerated ch13 r2 file is byte-identical (`cmp`) to the submitted one.
5. **Certificate (direct).** I ran `payload_kit.py cert` myself, out of repo, with all 11 POST files over the CURRENT dirty tree (items 176 and 178 included).
   - rc [0,0,0,0];
   - 0 undefined citations or references, 0 multiply defined, 0 bibtex warnings;
   - **Overfull hbox total 0, none above 2pt, max 0.000pt**;
   - 509 pages, 3,689,812 B;
   - probes 14/3/1/1/1/1;
   - `git diff --check` rc 0, with its control FIRED;
   - scratch trees removed; CERT PASS.
   - Apart from blank lines, my output is identical to `cert180-r2.out`. `git status` afterwards is unchanged, so nothing was written in the repository.
6. **Labels and language (direct).**
   - `thm:conservation` is defined once in `.tex` (ch11 L116). The other hit is the build-artefact `.aux` file.
   - No label is added, removed or changed. Status-vocabulary counts are identical PRE and POST in every file, including ch17 (16,2,11,5,2,7,2,0).
   - No process language appears in ch13 r2.
7. **Sibling sweep (direct, POST view).** I grepped the chapters for phrasing that claims the extra or entanglement stress is conserved on its own.
   - Outside appH, the only remaining hits are joint-conservation statements: appE L18, appJ L118, ch10 L410 "the sum is divergenceless", ch14 L221 "this conserved combination", and ch11 L422 (\(\rho_\Lambda\)).
   - appH L4101 has "does not derive … an extra conserved stress". That is a negation inside a no-go scope list, not a claim of separate conservation (Finding 3).
   - No fifth instance of the defect was found.

## Findings
1. **Severity: blocking (procedural only).** Location: ordinal-103 cadence (r1 Finding 2, carried).
   - **Finding:** the protocol 3(a) full scan of every current `chapters/**/*.tex` file is still pending. It is being done in split slices.
   - **Required action:** the slices should cover all manifest files over a tree that includes the 11 POST files, and report any contradiction with this package. If none is reported, the verdict becomes `ACCEPT` with no further revision.
2. **r1 Finding 1 (major): CLOSED.** S4 is added verbatim, with the pins, probes, backslash-delta pin and stale-phrase assertions as required. The certificate is re-run and clean.
3. **Severity: minor (record only, no action in this package).**
   - appH L4101 "does not derive … an extra conserved stress" is harmless as a negation. A later housekeeping pass could say "a separately conserved extra stress" or "an extra stress".
   - ch13 has pre-existing hard-coded chapter numbers: L409 "Chapter~15" (on the same line as P09), L346 "Chapters~3--12" and L323 "Chapter~16". These breach the `\ref` convention but predate this package and fall outside its scope. They are candidates for a separate housekeeping edge.
4. **r1 Finding 3: adopted, verified accurate** (Check 2). **r1 Finding 4:** record only, unchanged.

## Scope of what is established
- **Established (textual).**
  - `thm:conservation` gives joint conservation of the total stress only.
  - The four sites (appE L16, appJ L118, ch18 L6, ch13 L338-339) claimed more than that, and the replacements state exactly the theorem's content.
  - ch13 L344-345 now states the framework's requirement (a summand of a conserved total) without implying separate conservation.
- **Established (compile and scan).** The 15 `Problem`-prefixed `sec:status-I` references are the complete set, and they now print the correct letter.
- **Classification.** The stress corrections are M3 in kind, a correction of merged claims (PRIOR-CLAIM-ERROR, the same family as item 178). The reference fixes are housekeeping. Nothing is DERIVED or PROGRAMME-CONDITIONAL output.
- **Labels.** No label changes. Problem I stays OPEN / OPTIONAL / PROGRAMME CONDITIONAL, and every critical-path problem keeps its current label. This is not a breakthrough.
- **Remaining open.** Problem I itself, the dynamical origin of the drag, as recorded in `sec:status-I`.

## Recommended disposition
Integrate once the split-scan slices report no contradiction; the verdict then becomes ACCEPT. The integrator re-checks each PRE pin and replaces each file wholesale with its spliced file:

| file | PRE sha1 / B | POST sha1 / B | spliced file |
|---|---|---|---|
| chapters/appE-rar-bridge.tex | 610044a67f19d5c1f5c40121b7b21698ed9137e6 / 13921 | ac5f76962a5ae3dd9f2743cc8d0c3afd92f1b8e5 / 14044 | appE-rar-bridge-spliced-r1.tex |
| chapters/appJ-summary.tex | 97d712d72c0ffeebd16a357b4421065ce8b4be4e / 5721 | 505a34f09c658e52121a2ec4636f471db4cef34f / 5814 | appJ-summary-spliced-r1.tex |
| chapters/ch18-epilogue.tex | f529a3690c924011463c8966791580a3f5c2b2f2 / 4319 | 6f32f4a39a3b130e6522d702e934e6427beedb15 / 4399 | ch18-epilogue-spliced-r1.tex |
| chapters/appC-integrator.tex | 223e0c4694449e2dd152143c4c284d8e8e3b3e22 / 7889 | 0a88b1f183299d732528804a08aa2fb1cd91aeb8 / 7901 | appC-integrator-spliced-r1.tex |
| chapters/ch02-preliminaries.tex | a3526d1fc2b9b617d2560d5c7ff68221b5c7e895 / 23615 | b009e50e31263479452dde65434c37eaa74e239b / 23627 | ch02-preliminaries-spliced-r1.tex |
| chapters/ch06-entanglement-equilibrium.tex | fa2221221e0c3ba7c8c1e1c22e38d11ac87af029 / 20170 | 693d82a1fe35cdf7d7b74c14e2476848246f9506 / 20182 | ch06-entanglement-equilibrium-spliced-r1.tex |
| chapters/ch10-lorentz-locking.tex | cc39a5baa3d692fd97b01bb8ba81b061c57cc2c4 / 18486 | 13aa049fead9528eaab0afeeac36d6d820813061 / 18498 | ch10-lorentz-locking-spliced-r1.tex |
| chapters/ch11-conservation.tex | eaba42f96af5dfef63604da73c0d8622d8d46708 / 18360 | ccb796f5ddebb7abc561b27c4172ded77806b827 / 18379 | ch11-conservation-spliced-r1.tex |
| chapters/ch13-cores-galaxies.tex | f305038a11bd66ccca103867375ad4567e5f5e04 / 17258 | 3995a0adb2ad1fd4e9e244a2caab2da9d738ed60 / 17374 | ch13-cores-galaxies-spliced-r2.tex |
| chapters/ch14-dissipation.tex | b01bd8322474cda0ccc6297fa4ce1b00ea1bce81 / 17372 | f074631d092fb6b63cef70215fc0f320e1a5e7a1 / 17432 | ch14-dissipation-spliced-r1.tex |
| chapters/ch17-agenda.tex | 1a5fb39b47ff9e8eec0f7da349b1e048b1f764db / 39763 | 76e2d8bfbb938631eae3295fa3caef30097e6e34 / 39763 | ch17-agenda-spliced-r1.tex |

All spliced files are in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\180-conserved-stress-and-problem-ref-housekeeping\`. Run `scripts/build_check.py` after the splice.

## Corrected snippet
None needed. The r2 text is accepted as submitted, pending the scan slices.
