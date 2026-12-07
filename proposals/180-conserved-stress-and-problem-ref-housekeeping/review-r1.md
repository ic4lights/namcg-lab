VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 1/1

## Verdict
All 18 edits are correct, reproduce byte for byte, and compile cleanly over the current tree. Two things remain before acceptance. First, the package misses a fourth merged instance of the same defect at ch13 L337-338, "NAMCG obtains an extra conserved tensor from entanglement", in a file this package already edits. Second, the full scan required at ordinal 103 (protocol 3(a)) has not been done; for that part alone this review is `NEEDS EVIDENCE`.

## Source reading
- **Mode.** Digest + targeted reads. **This is not a full scan.**
- **Why no full scan.** The current `chapters/*.tex` manifest has 30 files totalling 1,518,113 B. `chapters/appH-microscopic-proofs.tex` alone is 1,099,215 B. That does not fit one review context.
- **Scan status for ordinal 103.** The protocol 3(a) scan is **PENDING (`NEEDS EVIDENCE`, scan portion only)**. The orchestrator should dispatch split scan slices, as at ordinal 98.
- **Read in full, live working tree:**
  - ch11 L1-160 (split, `eq:Tent-var`, Noether section, `thm:conservation` including its last sentence L137, proof, start of remark);
  - ch11 L215-374 (`prop:allowed-drag`, `eq:exchange` L311-317, sites P05-P08, "What this chapter has not done");
  - ch06 L280-305 (`def:Uent`);
  - appF L86-96 and ch01 L300-312 (item-178 accepted wording);
  - ch04 L272-280;
  - ch17 L576-600 (Problem I paragraph);
  - appH `sec:status-I` header (L4940-4950), plus a grep of L4943-5100 for the static-tail paragraph (it exists at section-relative L98-111);
  - ch13 L176-186, L246-254, L320-348;
  - ch16 L54-60 and L157-163;
  - ch17 L38-44, ch01 L60-67, ch12 L12-18, ch15 L280-286, appH L2574-2582;
  - `namcg-book7.tex` include order;
  - review-178-r2 header and L72-74;
  - the frontier edges `CORR.appE-appJ-ch18-conserved-extra-stress` and the item-178 record.
- **Read in full, POST files:**
  - appE L1-50;
  - appJ L20-50 and L84-130;
  - ch18 L1-26;
  - the context of all 15 reference sites (appC L165-169, ch02 L482-488, ch06 L340-345, ch10 L410-415, ch13 L404-410, ch14 L26-30, L146-152, L196-200, L309-314, L358-365).
- **Digest.** Not relied on for any verified claim. The working tree is dirty by design (items 176 and 178 are uncommitted in appH, ch01, ch04, appF and bib), so every passage above was read directly. No file was unreadable.

## Claim under review
1. **Stress wording.** appE L16 "a conserved extra tensor", appJ L118 "a divergenceless entanglement stress" and ch18 L6 "a divergenceless entanglement stress" overstate `thm:conservation`. That theorem gives only \(\nabla^\mu(T^{\rm matter}+T^{\rm tensor}+\Tent)_{\mu\nu}=0\) and says "Separate conservation of any one summand is not implied". The package rewords each site to joint conservation.
2. **Problem references.** 15 `Problem~\ref{sec:status-I}` sites print "Problem L.9". The package rewrites them:
   - 13 become "Problem~I (Section~\ref{sec:status-I})";
   - ch11 L332 becomes "Problem~I";
   - ch17 L593 becomes "Section~\ref{sec:status-I}".

**Target.**
- The two frontier housekeeping edges.
- Problem I (problem-ledger appendix, verbatim): "Status: OPEN. Priority: OPTIONAL falsifiable phenomenological extension; prerequisite only if drag is claimed as derived or predicted. Completion: PROGRAMME CONDITIONAL." This package does not change it.
- No critical-path problem (A, B, C, D1, E, F, G-derived, N per the current Chapter 17 criterion) is targeted or relabelled.

## Checks performed
**Pins (direct verification).**
- I re-hashed all 11 PRE files: they match the proposal table (sha1 and bytes).
- `git hash-object` equals `HEAD:` (43100d5) for all 11, and `git diff --stat` over them is empty. Raw sha1 of `git show HEAD:` differs only because of `core.autocrlf=input` (LF blobs against a CRLF working tree). This is expected.
- I re-hashed all 11 POST files: they match the table.

**PRE→POST diff (direct verification).** `diff` of each PRE against its spliced file shows exactly the 18 stated sites and nothing else:
- appE 16-17 → 16-19;
- appJ 118 → 118-120;
- ch18 6 → 6-7;
- one line at each of the 15 P sites.

No other byte changes. ch10 keeps its pre-existing missing final newline.

**Encoding (direct verification).** All 11 POST files have no BOM, 0 non-ASCII bytes, 0 bare LF, 0 lone CR and 0 control bytes.

**Reproduction pack (direct verification).**
- I ran `payload_kit.py selftest` in an out-of-repo mirror: SELFTEST PASS, 23 controls.
- I ran `make180.py` in a mirror at `C:\Users\redgi\AppData\Local\Temp\claude\e183f96696156b12\9cd9332b-cbe9-4fa7-8f0d-ee67449c893c\scratchpad\m180`:
  - rc 0; `MAKE180 PASS`;
  - 348 `CTRL-FIRED`, 0 `DEAD`, 18 `payload guards: CLEAN`;
  - the output is identical (`diff -w`) to `make180-r1.out`;
  - the 11 regenerated spliced files are byte-identical (`cmp`) to the submitted ones.
- Script hashes match the journal: `edit180_r1.py` a1f5666c…, `make180.py` edb18773….

**Certificate (direct verification).** I ran `payload_kit.py cert` myself, out of repo, with the 11 POST files over the current dirty tree (items 176 and 178 included):
- rc [0,0,0,0];
- 0 undefined citations or references, 0 multiply defined;
- Overfull hbox total 0, none above 2pt;
- 509 pages, 3,689,512 B;
- probes 14/2/1/1;
- `git diff --check` rc 0 with its control FIRED;
- CERT PASS.

This is identical to `cert180-r1.out`.

**Mathematics and wording (direct verification against ch11).**
- The theorem's conclusion is `eq:cons-thm` (the sum only), and L137 excludes separate conservation. `eq:exchange` shows explicitly that \(\nabla^\mu\Tent\) may be non-zero when compensated by the other summands.
- **S1 (appE).** "under the hypotheses of Theorem~\ref{thm:conservation} that tensor is conserved only jointly with the matter and tensor stresses" is exact.
  - "an extra tensor obtained by varying an entanglement functional of baryonic regions" is pre-existing text with "conserved" removed. It matches `eq:Tent-var` (metric variation of \(S_{\rm ent}[g]=-\int dt\,U_{\rm ent}[g]\)), `def:Uent` (\(U_{\rm ent}=-\lambda I(A:B)\) over condensed regions) and appF L93-94 "entanglement stress of baryonic regions".
  - It adds no new claim.
  - "that statement has three immediate consequences" (L20-34) does not use separate conservation.
- **S2 (appJ) and S3 (ch18).** "divergenceless only jointly" / "conserved only jointly with the matter and tensor stresses (Theorem~\ref{thm:conservation})" match the theorem and item-178's ch01 L308-311 and ch04 L277-278.
  - The theorem's hypotheses are carried by the surrounding text: appJ says "from the proved chain", and ch18 L7-9 says "complete only under the named assumptions".
  - The wording is not over-qualified.
  - appJ L33-43 (total stress) is untouched and correct, and appJ L90 is about the drag, not a conservation claim.

**Reference sweep (direct verification).** My own byte-level scan (`refs.py` in the scratchpad) over every `chapters/**/*.tex`:
- It covers `\ref|\cref|\Cref|\autoref|\nameref|\pageref|\hyperref` applied to any `sec:status*` label, and records the preceding word with whitespace and newlines collapsed.
- It finds 95 references:
  - 63 preceded by "Section";
  - 12 by "(Section";
  - 1 by "Sections" and 1 by "and" (appH L5473);
  - 2 at ch06 L68 (Appendix~...--...);
  - **exactly 15 preceded by "Problem"**, all `sec:status-I`, all outside appH, matching P01-P15.
- `grep -E 'Problems?(~|\s)*\\[a-zA-Z]*ref'` for other labels returns nothing, and no line ends in a dangling "Problem~".
- The aux file confirms `sec:status-I` → L.9, A → L.1, B → L.2, so the defect is real.
- Every replacement reads correctly in context. P07 is in the same section as P06, six lines later.
- ch06 L68 prints "Problems A and B in Appendix L.1–L.2". Both letters are in the words, so it does not print wrongly.

**ch17 L593.** The status line of the Problem I paragraph is L582 ("OPEN; OPTIONAL falsifiable phenomenological extension"), and it is unchanged. L593 is a pointer inside the target description: a 70 B → 70 B swap of "Problem" for "Section". It is accurate, because the static tail is recorded in `sec:status-I`. It is not a definition, assumption, scope or status passage, so protocol 3(c) is not triggered. The ch17 status-vocabulary counts are identical PRE and POST.

**Other.** No label is added or changed (the three used are each defined once). There is no process language and no fixed critical-problem list. No citations are involved.

**Sibling-defect sweep.** I ran my own grep for separate-conservation phrasing across chapters. It found the three package sites plus **ch13 L337-338** (Finding 1).

## Findings
1. **Severity: major.** Location: `chapters/ch13-cores-galaxies.tex` L337-338 (`sec:ch13-not`).
   - **Finding:** "NAMCG obtains an extra conserved\r\ntensor from entanglement." asserts separate conservation of the entanglement tensor. This is the same M3-kind defect as S1-S3. It is missing from the package, and from the frontier edge, probably because the word order is inverted and the phrase breaks across a line.
   - **Reason:** `thm:conservation` L137 and `eq:exchange` contradict it. The package states "Three merged sentences say..." as if the family were complete, and ch13 is already one of its edited files (P09).
   - **Required action:** add an S4 replace-once at ch13 L337-339 using the item-178/180 wording (see Corrected snippet). Then:
     - update the ch13 POST pin, the backslash-delta pin (`+\ref`) and the stale-phrase assertion;
     - regenerate `make180` output and the certificate;
     - add a probe for the new phrase;
     - re-run an Overfull check.
2. **Severity: blocking (procedural, scan portion only).** Location: ordinal 103 cadence.
   - **Finding:** the protocol 3(a) full scan of every current `chapters/**/*.tex` file has not been done. It does not fit one context (1.52 MB; appH 1.10 MB).
   - **Required action:** the orchestrator should dispatch split scan slices covering all 30 manifest files, as at ordinal 98, over the tree that includes the POST files of this package. The final ACCEPT depends on the slices reporting no contradiction with this package.
3. **Severity: minor (optional, not required).**
   - **Location:** ch13 L343-345, "a non-conserved extra density". **Reason:** it could be read as demanding separate conservation. In context it means a density not embedded in a conserved total stress. The researcher may tighten it to "an extra density outside a conserved total stress" in the same S4 edit; not required.
   - **Location:** ch16 L157, the heading "Non-conservation of the extra stress." **Reason:** the body correctly invokes the total-stress theorem. No action is needed.
4. **Severity: minor (record only).** Location: ch06 L68, "Appendix~\ref{sec:status-A}--\ref{sec:status-B}". It prints correctly and is correctly left out of this package. "Sections~" would be more precise, but this is not a defect.

## Scope of what is established
- **Established (textual).** `thm:conservation` gives joint conservation of the total stress only. appE L16, appJ L118, ch18 L6 and ch13 L337-338 each assert more (separate conservation). The S1-S3 replacements are accurate, minimal and consistent with the item-178 wording.
- **Established (compile and scan).** The 15 `Problem~\ref{sec:status-I}` sites are the complete set of `Problem`-prefixed `sec:status-*` references in `chapters/` (none in appH), and the replacements print the correct letter.
- **Classification.** The stress corrections are M3 in kind (correction of merged claims; PRIOR-CLAIM-ERROR, the same family as review-178-r2). The references are housekeeping.
- **Labels.** No status, priority or completion label changes. Problem I stays OPEN / OPTIONAL / PROGRAMME CONDITIONAL. Every critical-path problem keeps its current label; nothing is DERIVED or closed. Not a breakthrough.

## Recommended disposition
Revise (r2: add S4 at ch13). Integrate after the r2 re-review and the clean split full-scan slices. The r1 pins below are verified; ch13's POST pin will change in r2. The other 10 POST pins should remain valid if r2 touches only ch13.

| file | PRE sha1 / B (= HEAD 43100d5 blob) | POST sha1 / B (r1, verified) |
|---|---|---|
| appE-rar-bridge | 610044a67f19d5c1f5c40121b7b21698ed9137e6 / 13921 | ac5f76962a5ae3dd9f2743cc8d0c3afd92f1b8e5 / 14044 |
| appJ-summary | 97d712d72c0ffeebd16a357b4421065ce8b4be4e / 5721 | 505a34f09c658e52121a2ec4636f471db4cef34f / 5814 |
| ch18-epilogue | f529a3690c924011463c8966791580a3f5c2b2f2 / 4319 | 6f32f4a39a3b130e6522d702e934e6427beedb15 / 4399 |
| appC-integrator | 223e0c4694449e2dd152143c4c284d8e8e3b3e22 / 7889 | 0a88b1f183299d732528804a08aa2fb1cd91aeb8 / 7901 |
| ch02-preliminaries | a3526d1fc2b9b617d2560d5c7ff68221b5c7e895 / 23615 | b009e50e31263479452dde65434c37eaa74e239b / 23627 |
| ch06-entanglement-equilibrium | fa2221221e0c3ba7c8c1e1c22e38d11ac87af029 / 20170 | 693d82a1fe35cdf7d7b74c14e2476848246f9506 / 20182 |
| ch10-lorentz-locking | cc39a5baa3d692fd97b01bb8ba81b061c57cc2c4 / 18486 | 13aa049fead9528eaab0afeeac36d6d820813061 / 18498 |
| ch11-conservation | eaba42f96af5dfef63604da73c0d8622d8d46708 / 18360 | ccb796f5ddebb7abc561b27c4172ded77806b827 / 18379 |
| ch13-cores-galaxies | f305038a11bd66ccca103867375ad4567e5f5e04 / 17258 | 451b86f0592faf516fe54c919c8af9ed5650c13e / 17270 (**superseded in r2 by S4**) |
| ch14-dissipation | b01bd8322474cda0ccc6297fa4ce1b00ea1bce81 / 17372 | f074631d092fb6b63cef70215fc0f320e1a5e7a1 / 17432 |
| ch17-agenda | 1a5fb39b47ff9e8eec0f7da349b1e048b1f764db / 39763 | 76e2d8bfbb938631eae3295fa3caef30097e6e34 / 39763 |

## Corrected snippet
S4, `chapters/ch13-cores-galaxies.tex` L337-339. It needs no new physics and no extra assumption, and it copies the S1/S3 qualifier. Replace once:
```latex
acceleration scale \(a_0\). NAMCG obtains an extra conserved
tensor from entanglement. If \(\mu_{\mathrm{ent}}\) happens to
```
with
```latex
acceleration scale \(a_0\). NAMCG obtains an extra tensor from
entanglement, conserved only jointly with the matter and tensor
stresses (Theorem~\ref{thm:conservation}). If \(\mu_{\mathrm{ent}}\) happens to
```
Use CRLF throughout. The Overfull hbox count must be re-verified by the r2 certificate.
