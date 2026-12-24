VERDICT: ACCEPT | MILESTONE: M3 | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
I recommend a bare ACCEPT. r2 applies my three r1 fences byte for byte and changes nothing else in the payload. It also fixes the F1 and F4 record errors. Every POST hash I recomputed independently matches, and the certificate passes. The r1 maths does not change in this round, and I re-checked it in r1 by separate methods.

**On the flags.** `PRIOR-CLAIM-ERROR` does not apply to this package's text. The payload contains no false prior claim; it is the correction. The flag only records the merged error that r1 found and that this payload corrects: the claim that eq:Top-FP "holds for that full theory". That corrected merged error is why this is M3. I have not repeated the flag so that it is not counted twice.

## Source reading
- **Method:** digest plus targeted reads. This is not a new literal full scan.
- **Re-hash:** I re-hashed all 30 `chapters/**/*.tex` files against `scratch/gk267/manifest-sha1.txt`, using only the 40-hex lines (the file also contains size lines). Exactly 4 files differ, with these live hashes:
  - appB `0ad481d1…`
  - appH `c1a420e0…`
  - ch06 `d56f4bf7…`
  - ch07 `0f94c11d…`
- **Carry-over:** these are the same four files with the same hashes as at r1, so the tree has not moved since my r1 review. My r1 coverage therefore still holds: the literal full scan at ordinal 182, plus full reads of ch07, ch06 and appB and of the whole new appH block (L3663–3767).
- **New reads this round:**
  - ch07-spliced-r2 L36–48 (E1 in context);
  - L140–215 (E2 in context and `sec:ch7-area`, where c is defined at L201–203: "h_{μν}=c T_{μν} … (c=1 in eq:h-is-T)");
  - L370–380 (the Remark after thm:mT);
  - appH-spliced-r2 L4246–4251 (E3 in context and the next paragraph).
- **Scan triggers:** 3(c) is still not triggered (same reasoning as r1). The next 3(a) rotation scan is due at ordinal 187. No files were unreadable.

## Claim under review
- **Claim:** the same as r1, an M3 correction of ch07 `sec:ch7-stress` (review-268 F7) bundled with F8 (appH sign convention).
  - Under the eq:T-def rule, eq:Top-FP is not a consequence for the full theory. The one exception is Σ=0 in the h=cT reading with c=2.
  - eq:Top-FP is a posited form.
  - In appH, the source-stress sign is a stated convention (λ=−2/c). With the eq:T-def sign the requirement would be G_T=−G_A.
- **Context problem B (appH sec:status-B):** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." ch17 reads "CRITICAL PATH; OPEN". The two agree.

## Checks performed
**Pinned artefacts.** Their sha1s match the pack:
- `make_payload_r2.py` 9ff7df9d…
- `indep_post_r2.py` be5625e8…
- `edits_r2.txt` b03fd54b…
- `review-r1.md` bd26a84e…
- `topfp_check.py` ce4cc1dc…
- the r1 spliced files are still d2fbd4d1 and 6ee545b2.

**Generator** (re-run, output written to scratch):
- rc 0; 77 CTRL-FIRED, 0 CTRL-DEAD; `GENERATOR OK`.
- Snippet fidelity, the 3 snippet-drift controls, "E3 second sentence byte-identical to r1", and the F1 assertion with its 4 controls all pass.
- The r1-only wording is absent from POST (3 controls).
- The live chapter files are unchanged after the run (re-hashed).

**`indep_post_r2.py`:** Path A and Path B agree for both files, and both reverse to PRE.

**Kit selftest:** `SELFTEST PASS (23 positive controls fired…)`.

**Certificate** (my own out-of-repo run, matches cert_r2.out):
- rc [0,0,0,0]; 0 undefined and 0 multiply defined references; bibtex 0.
- Overfull hbox: 0 total, 0 above 2pt.
- 627 pages, 4434529 B.
- Each of the 4 probes found once; the trailing-space control FIRED; `CERT PASS`.

**Independent fidelity check (my own code):**
- I pulled the three ```latex fences out of the "## Corrected snippet" section of review-r1.md with a line scan.
- I substituted them into edits_r1.txt for the three r1 spans: the 3-line "is therefore not … superpotential" span, the "which the second reading gives for c=2" span, and the "has the sign of" sentence.
- The result equals edits_r2.txt byte for byte.
- `diff edits_r1.txt edits_r2.txt` shows exactly those three hunks. So E1 NEW, all three OLDs and the second E3 sentence are unchanged from r1.

**Independent POST** (my own `@@@` parser, LF→CRLF, replace-once on live PRE):

| File | OLD counts | POST sha1 | Bytes | Bare LF/CR | BOM | Label multiset |
|---|---|---|---|---|---|---|
| ch07 | 1, 1 | df37ddd3e8ac00ebef812486a60dbd63407bda7b | 28725 | 0 | none | unchanged |
| appH | 1 | 79a3a97e6f377cb7890072627b5efd96d2cb9369 | 1529941 | 0 | none | unchanged |

**F1:**
- eq:Top-FP differs from PRE by exactly the removal of the comma in `\Sigma_{\rho\mu\nu},` (−1 B); PRE with that comma removed equals POST.
- eq:Top-improved and eq:Top-norm are byte-identical.

**F4:** I re-ran `topfp_check.py` at seed 5151: ALL PASS, rc 0. C5 printed `(-s5) * E`, against `(s1)` at seed 9137 in r1. The script asserts the invariant at L239 (one free constant, and the divergence is a constant multiple of E), not the printed string. The restated record is correct.

**\ref targets:**
- `sec:ch7-area` is defined once (spliced ch07 L184), and the c it supplies is defined in that section.
- `thm:mT`, `sec:status-B`, `eq:T-def`, `prop:ward`, `ch:conservation` and `eq:FP-eom` are all present.
- The certificate reports 0 undefined references.

**Reading in context:**
- **E2:** the exception now stands next to the claim. It is exact under the r1 derivation: R-h gives λ=2/c, so λ=1 exactly when c=2, and R-bg gives no member. "The case Σ=0 is the bulk response" now flows without repeating the exception. ch07 L226–231 and the Remark at L374–380 ("gives λ=2/c … the opposite sign, λ=−2/c") stay consistent.
- **E3:** "is taken with" marks the convention, and "with c as in Section~\ref{sec:ch7-area}" separates this c from the next paragraph's "c ρR[g_ρ]". The second sentence then follows correctly.
- **Wording:** no process language, and no repeated status line.

## Findings
None. Each r1 finding is resolved and none is reopened:
- **F1:** the record is corrected and the generator asserts it.
- **F2:** applied verbatim.
- **F3:** applied verbatim.
- **F4:** the invariant is restated.

The routed items are unchanged and outside this payload:
- R1: the prop:ward definition-level ambiguity, for fundamentality;
- R2: optional tidy;
- R3: optional tidy;
- F9, the F10 audit, and ledger ## 267 R2–R8.

## Scope of what is established
This is unchanged from review-r1.

**DERIVED:**
- R-bg first-order stress = 0;
- the full-FP Euler–Lagrange expression at traceless h equals E−m_T²T;
- R-h gives λ=2/c;
- G^(1)[cT] = −(c/2)E, and G_T = c²/32π;
- the eq:T-def sign gives G_T=−G_A; the source sign gives G_T=G_A, equivalently λ=−2/c;
- ∂Σ = a·E for either parity;
- for the conformal Killing vector, the Σ term is bulk.

**Posited / conditional:**
- eq:Top-FP and eq:Top-improved as forms of the response;
- eq:Top-norm (Hypothesis 6);
- H6′;
- the source-sign convention, now marked as a convention.

**Status:** this is an M3 correction of merged critical-path text. No missing step of Problem B is derived, and B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.

**Ranked open routes** (unchanged):
1. The on-shell route (prop:mT-onshell), which is insensitive to which reading is used, together with obligations d1–d3 and the STRUCTURAL state-variation reading of ass:EE.
2. A derivation of which stress Assumption EE or the replica first law selects for T^op.
3. A structural fixing of c (F9).

## Recommended disposition
Integrate as-is. Integration must be atomic over both files:
1. **Re-verify PRE pins on the live tree:**
   - `chapters/ch07-massless-tensor.tex` = 0f94c11d25654e6c1f33da7a9be830f8cb9f31bb / 27976 B
   - `chapters/appH-microscopic-proofs.tex` = c1a420e0758fbd852f11d827b71462e728be3045 / 1529435 B

   If appH has moved (it is shared with other chains), stop unless the E3 OLD line still occurs exactly once. If it does, recompute the expected POST from the moved PRE and record it. Do not use the pinned POST in that case.
2. **Splice:** apply the three replace-once edits from `proposals/272-ch07-Top-FP-full-theory/edits_r2.txt`, converting LF→CRLF and writing UTF-8 without BOM.
   - E1 and E2 go into ch07; E3 goes into appH.
   - Equivalently, copy `proposals/272-ch07-Top-FP-full-theory/ch07-massless-tensor-spliced-r2.tex` and `proposals/272-ch07-Top-FP-full-theory/appH-microscopic-proofs-spliced-r2.tex`, but only if both PRE pins match exactly.
3. **Re-hash against the POSTs:**
   - ch07 = df37ddd3e8ac00ebef812486a60dbd63407bda7b / 28725 B (+749)
   - appH = 79a3a97e6f377cb7890072627b5efd96d2cb9369 / 1529941 B (+506)

   Both files must be CRLF-only with unchanged label multisets.
4. **Build:** run `python scripts/build_check.py` (0 undefined or multiply defined references, 0 Overfull hbox above 2pt, `git diff --check` clean).
5. **Labels:** leave every Status, Priority and Completion line untouched; no label is added or removed.

## Corrected snippet
None needed.
