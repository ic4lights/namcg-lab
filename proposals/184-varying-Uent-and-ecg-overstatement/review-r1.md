VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
I accept the package. All three defects are real, and each replacement is accurate and minimal. In particular, the narrowed ghost clause in ch08 says exactly what ch09 supports, and the new ECG wording agrees with ch09, ch13, ch17 and Problem J. I re-ran the reproduction pack in an out-of-repo mirror and it reproduces byte for byte. The certificate passes over the current tree.

## Source reading
- **Mode:** digest + targeted reads, not a full scan. I did not rely on `scratch/digest.md`. I read every relevant passage directly.
- **Working tree:**
  - The three target files equal HEAD d61f8db. I re-hashed all three PRE pins and they match.
  - The working tree is dirty with accepted, uncommitted integrations, as the 2026-10-15 directive expects. These include item 181 (appF, ch02, ch04, ch06 and others) and item 182: working-tree appH sha1 `d2f8e11c…` equals `proposals/182-…/appH-spliced-r2.tex`.
- **Protocol 3(d):** I applied it by reading the affected passages directly.
- **Scan determination:**
  - Ordinal 107 is not a cadence point. The last full scan was at 103.
  - Protocol 3(c) is not triggered. No definition, assumption (`ass:ECG` is untouched), scope statement or status/ledger passage changes. The ch08 edit only narrows a chapter-bridge summary sentence to match assumption text already in force.
  - No milestone verdict is issued.
- **Passages read in full:**
  - ch08 L395–411 (end of file);
  - ch09 L240–290 (`eq:fr-ECG`, items 2–3, `ass:ECG` and the following paragraph);
  - ch13 L118–136 (the remark), plus the use sites of `f-reg` and `U_ent` found by grep;
  - appH `sec:status-J` (L5229 onward, ledger label);
  - ch10 L400–416;
  - ch11 L1–20 and L60–80 (`eq:Tent-var`);
  - ch02 L177–184 (`eq:T-def`);
  - review-181 r1 finding 2;
  - scan-T5 N4 (L20);
  - ledger entries for ordinals 103–106;
  - grep hits for singularity/ECG and for regular-core profile use in ch09, ch13, ch15, ch17 and appJ.

## Claim under review
**(1) ch11 L9–10 and ch10 L409–410.** The text said \(\Tent_{\mu\nu}\) is obtained by varying \(U_{\mathrm{ent}}\). It now says it is obtained by varying \(S_{\mathrm{ent}}=-\int\mathrm dt\,U_{\mathrm{ent}}\), and ch10 adds `\eqref{eq:Tent-var}`. This sharpens the wording. It is not a correction to any displayed formula.

**(2) ch08 L409–411 (scan-103 N4).**
- Old: "Einsteinian cubic completion used later to regularize curvature singularities without reopening the ghost problem".
- New: "Einsteinian cubic model (Assumption~\ref{ass:ECG}), whose cubic term contributes nothing at quadratic order around flat space. Later chapters use it alongside a phenomenological regular-core profile that is not derived from it."

**Problems affected indirectly**
- Problem J, quoted verbatim: "Status: OPEN. Priority: OPTIONAL within the stated ECG model. Completion: PROGRAMME CONDITIONAL. The reduced results do not derive singularity resolution from the matrix theory."
- Problem I (the ch10 bridge pointer) is untouched.
- No critical-path problem (A, B, C, D1, E, F, G-derived, N) is affected.

## Checks performed
**Content: item 1 (verified directly)**
- `eq:T-def` is \(T=-\frac{2}{\sqrt{-g}}\delta S_{\mathrm m}/\delta g^{\mu\nu}\).
- `eq:Tent-var` applies the same rule to \(S_{\mathrm{ent}}=-\int\mathrm dt\,U_{\mathrm{ent}}\). This gives \(+\frac{2}{\sqrt{-g}}\delta\!\int\!U_{\mathrm{ent}}/\delta g^{\mu\nu}\).
- Applying the rule literally to \(U_{\mathrm{ent}}\) gives the negative of that. I re-derived this by hand; the sympy ratio of −1 agrees.
- The new phrases match `eq:Tent-var` exactly. The ch10 phrasing also matches the existing ch06 and appF usage.
- The defect is real: the phrase was ambiguous up to sign, as review-181 finding 2 recorded.

**Content: item 2 (verified directly)**
- The defect is real:
  - ch09 L253–257 calls the profile "a phenomenological regular-core model … not derived from~\eqref{eq:S-ECG}", with nonzero residual.
  - The ch13 remark says later uses are "this model, not a theorem".
  - Problem J and ch17 L598 say that singularity resolution is not derived.
  - "Used later to regularize curvature singularities" therefore overstated the record.
- The ghost narrowing is exact:
  - ch09 item 2 says only that \(\mathcal P\) "contributes no term quadratic in \(h_{\mu\nu}\)" around flat space.
  - Item 3 disclaims "general nonlinear or non-vacuum ghost freedom".
  - "Without reopening the ghost problem" was broader than this. The new clause is the elementary statement that curvature is \(O(h)\) around flat space, so a cubic invariant is \(O(h^3)\). That expansion statement holds whether or not flat space solves the equations. The \(\Lambda_{\mathrm{eff}}=0\) premise matters only for the spectrum claim, which ch08 no longer makes.
- The new wording neither over- nor under-claims against Problem J:
  - It asserts no singularity resolution and no exact solution.
  - "Used alongside … not derived from it" mirrors the ch13 remark.
  - It calls ECG a model and anchors it to `ass:ECG`, whose own text says "As a model assumption".
- The ch09 Bueno–Cano linear-spectrum property is no longer summarised in ch08. That is acceptable for a bridge sentence and is not an under-claim the ledger depends on.
- I found no other passage that claims ECG regularizes singularities (grep over chapters).

**Other content checks**
- **References:** `ass:ECG` is defined at ch09:278 and `eq:Tent-var` at ch11:66. The certificate shows 0 undefined and 0 multiply defined references. No label is added or removed.
- **Process language and labels:** there is no process language. The status vocabulary counts are equal in PRE and POST (make184 check plus an injected control). No label changes.

**Mechanics (verified directly in the mirror `C:/Users/redgi/AppData/Local/Temp/claude/e183f96696156b12/9cd9332b-cbe9-4fa7-8f0d-ee67449c893c/scratchpad/m184`)**
- **make184.py:** rc=0 and "MAKE184 ALL CHECKS PASS", with 69 CTRL-FIRED and 0 CTRL-DEAD. The output is byte-identical to `make184-r1.out`. The regenerated spliced files are byte-identical to the submitted ones.
- **PRE and POST hashes and sizes:**

| file | PRE (= HEAD) | POST | net change |
|---|---|---|---|
| ch08 | `fe313f3480ca550f8d82fa8d2f1f38f002bdb2be` / 17190 B | `0bfbb4c6cd8b14865e1a71ff91ec45b8787274cc` / 17305 B | +115 |
| ch10 | `13aa049fead9528eaab0afeeac36d6d820813061` / 18498 B | `a13d4797891deb9a140f28fc5ef387ae6cd822e8` / 18582 B | +84 |
| ch11 | `ccb796f5ddebb7abc561b27c4172ded77806b827` / 18379 B | `77c8853919be614a3fae33b3d5ea8e4678f5e6dc` / 18414 B | +35 |

- **Independent `diff` of PRE against POST:** each file changes only at the stated hunk (ch08 410–411 → 410–413; ch10 410 → 410–411; ch11 10). Each old block occurs once, as confirmed by `replace_once` and its teeth.
- **Line endings and bytes:** all POST lines are CRLF. ch08's missing final newline at end of file is preserved. There is no BOM, no non-ASCII byte, no control byte, no bare LF and no bare CR.
- **`payload_kit selftest`:** PASS (23 controls).
- **`payload_kit cert`:** run out of repo over the current working tree with the 3 POST files.
  - rc=[0,0,0,0]; 0 undefined citations or references; 0 multiply defined.
  - Overfull hbox: 0 in total, 0 above 2pt.
  - 515 pages; probes returned 1 and 10.
  - The throwaway `git diff --check` is clean and its control FIRED. Result: CERT PASS.
- `git status` was unchanged after my runs.

**Literature:** no citations were added. Nothing was checked by citecheck because there was nothing to check.

## Findings
1. **Minor, recorded only (no action needed for this package).**
   - **Location:** ch13 L184 and L357–358.
   - **Finding:** these passages still say "variation of / varying \(U_{\mathrm{ent}}\)".
   - **Reason:** they have the same harmless ambiguity, but they are outside the dispatched file scope.
   - **Required action:** none here. Keep them as a follow-up sweep, as the proposal already does.
2. **Minor, recorded only.**
   - **Location:** ch08 L407 ("Chapter~9") and ch10 L406 ("Chapter~11", "Chapter~7").
   - **Finding:** these chapter numbers are hard-coded in existing text that this package does not change. The issue was already recorded in scan-T5.
   - **Required action:** none here.

There are no blocking or major findings.

## Scope of what is established
- **Established, consistency level:**
  - \(\Tent\) is the metric variation of \(S_{\mathrm{ent}}=-\int\mathrm dt\,U_{\mathrm{ent}}\). This is a definition (`eq:Tent-var`).
  - The ECG cubic term is \(O(h^3)\) around flat space. This is an identity.
  - ECG enters only as a model (`ass:ECG`).
  - The regular-core profile is phenomenological and not derived from ECG. This is as already recorded.
- **Not established, and not claimed:**
  - singularity resolution;
  - an exact ECG regular-core solution;
  - nonlinear or non-vacuum ghost freedom.
- **Problem status:** Problem J remains OPEN, OPTIONAL within the stated ECG model, and PROGRAMME CONDITIONAL. No label change.
- **Classification:** housekeeping. This is not M3, for three reasons:
  - The ch10/ch11 phrases displayed no formula and deferred to `eq:Tent-var`, so they carried no sign error.
  - The ch08 overstatement is in a non-load-bearing bridge sentence. Detailed text in force already contradicts it, and it was already recorded as minor N4 at scan 103.
  - MILESTONE.md lists such corrections as routine.
- **Fallback:** not taken. The full package scope is preferred, because the N4-only fallback would leave the unsupported "without reopening the ghost problem" in place.

## Recommended disposition
Integrate as is, using the full scope rather than the fallback.

**Before splicing:** re-check the PRE pins against the then-current tree.

| file | PRE sha1 / bytes | POST sha1 / bytes |
|---|---|---|
| `chapters/ch08-heat-kernel.tex` | `fe313f3480ca550f8d82fa8d2f1f38f002bdb2be` / 17190 | `0bfbb4c6cd8b14865e1a71ff91ec45b8787274cc` / 17305 |
| `chapters/ch10-lorentz-locking.tex` | `13aa049fead9528eaab0afeeac36d6d820813061` / 18498 | `a13d4797891deb9a140f28fc5ef387ae6cd822e8` / 18582 |
| `chapters/ch11-conservation.tex` | `ccb796f5ddebb7abc561b27c4172ded77806b827` / 18379 | `77c8853919be614a3fae33b3d5ea8e4678f5e6dc` / 18414 |

**Source files:**
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/184-varying-Uent-and-ecg-overstatement/ch08-heat-kernel-spliced-r1.tex`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/184-varying-Uent-and-ecg-overstatement/ch10-lorentz-locking-spliced-r1.tex`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/184-varying-Uent-and-ecg-overstatement/ch11-conservation-spliced-r1.tex`

**After splicing:** run `scripts/build_check.py`.

## Corrected snippet
None required.
