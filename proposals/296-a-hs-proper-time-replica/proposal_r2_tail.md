```

**Authoritative bytes:** `payload_appH_r2.crlf.tex` (sha1 4d9c2490131bc70eb050c772cea5848d4c3ba076, 9777 B, 54 CRLF). The LF source is `payload_src_appH_r2.tex` (sha1 4961c5d7c070ef8463289b93d27b479ab66a35c4). The block above is byte-identical to that source; `assemble_proposal_r2.py` asserts this.

- **Stale passages elsewhere:** none are made false.
  - The 209 (vi) supposition of "a kernel that varies slowly on the scale |b|" stays correct as a conditional hypothesis.
  - The new paragraph records three things, by reference to "item (vi) of the preceding paragraph": that this hypothesis does not by itself exclude Λ³ half-space terms, what takes its place, and that the resulting order in |b| differs.
  - (vi) itself is not edited.
- **References** (verified to exist and to be unique; cert 0 undefined):
  - `sec:status-B` ×2;
  - `eq:LUV-def`;
  - `ass:emergent-op`;
  - `\cite{BisognanoWichmann1976}` (bib L267, already cited in appH).

  No new labels and no bib change.

## Verification scripts

- **Unchanged from r1:** `verify_296.py` (sha1 972964c95ca0cc69eafee3a4a3383c59024e964b) and its outputs `verify_296.out` and `verify_296_offdef.out`. The gatekeeper re-ran these and got byte-identical output.
- **`fix_r2.py`** (sha1 979f07c39e51ece9d26fa14be3fac660469cf173). It applies Fixes A–D verbatim to `payload_src_appH_r1.tex`, asserting each anchor count is 1, and writes `payload_src_appH_r2.tex`.
- **`make_payload_r2.py`** (sha1 5f83e67fb6e95775dddf1c4b5a1ecbf84b6415a4). It is `make_payload_r1.py` with r2 file names, plus an r2-fixes guard: every Fix A–D string occurs once and the superseded r1 wording is absent, with its own positive control. It runs these checks in order:
  - PRE pin;
  - full-anchor uniqueness and the 209 context;
  - kit guards (24 controls);
  - backslash survival and its control;
  - status tokens and their control;
  - number provenance and its control;
  - splice and POST;
  - r2-fixes guard and its control.
- **`make_payload_r2.out`** (sha1 2394bd9ebcc0cc9c849bc1a5b3ed4d4d19efc14f): 28 CTRL-FIRED, 0 CTRL-DEAD.
- **Independent POST:** `pre.replace(anchor, ins+anchor, 1)` gives the same sha1 and length as `appH-microscopic-proofs-spliced-r2.tex`. The INS is ASCII, with no BOM, 0 bare LF and 0 bare CR, and ends in CRLF CRLF.
- **`cert-r2.log`** (sha1 539f06776c80714394dce7563af9220fa52324e9).
- **`diff_r1_r2.txt`** (sha1 b530014472012f47011165616fcb2ae991b6f6dd): the exact change list, followed by `diff` of the r1/r2 LF sources.

r1 artifacts are preserved unchanged.

**Reproduction pack.** Run from the repo root; each run takes at most 10 min.

```
python proposals/296-a-hs-proper-time-replica/verify_296.py            -> ALL CHECKS PASS (40)
python proposals/296-a-hs-proper-time-replica/verify_296.py --offdef   -> ALL CHECKS PASS (38)
python proposals/296-a-hs-proper-time-replica/fix_r2.py  (cwd = proposal folder) -> Fix A..D applied (anchor count 1); 9722 B
python proposals/296-a-hs-proper-time-replica/make_payload_r2.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/296-a-hs-proper-time-replica/appH-microscopic-proofs-spliced-r2.tex
```

**Expected invariant lines:**

```
PRE 68740cdb593d055063229cec06e52f3684db9b3a 1670064 B
anchor: full Missing-step anchor occurs exactly once (short form occurs 9 times)
anchor context: preceded directly by the item-209 paragraph closer
payload guards: CLEAN   (+24 kit CTRL-FIRED lines)
backslash-survival: CLEAN ; CTRL-FIRED backslash-survival
status/hard-number tokens: CLEAN ; CTRL-FIRED status-tokens
numbers in payload: [b'0', b'0.1', b'1', b'10', b'12', b'2', b'4', b'48', b'6', b'7'] ; unlisted: []
CTRL-FIRED number-provenance
INS 4d9c2490131bc70eb050c772cea5848d4c3ba076 9777 B 54 CRLF
POST 59c058c91ba33917e3c1006ea6f0ef8bf90e58a1 1679841 B (= PRE + INS: True)
insert at PRE line 2731 (before the Missing step of Problem A)
r2 fixes A-D: PRESENT, r1 wording: ABSENT ; CTRL-FIRED r2-fixes
CERT: rc=[0, 0, 0, 0]; undefined citations: 0, undefined references: 0, multiply defined: 0;
      Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 674 pages; git diff --check rc=0, control FIRED; CERT PASS
```

## Decisions Taken

- **Fixes A–D are applied verbatim.** Each was checked against the PRE: the 209 (vi) wording at range lines 67 and 69, and B's Δ_n at L3584. No error was found. Paraphrasing the fixes was rejected because it would only add surface to re-review.
- **The integrated 209 (vi) text is not edited.** This agrees with the review's judgement that neither M3 nor PRIOR-CLAIM-ERROR applies. The new paragraph supplements (vi) and reconciles the order in |b| explicitly.
- **r1 artifacts are kept byte-for-byte**, with new r2 files beside them, so the audit trail stays intact.

## Milestone assessment

Routine. The package gives an exact lemma and a sharpened conditional. No critical-path step is derived, and H_S′ remains an assumption.

## Status-label recommendation

- **Critical-path set** (ch17 + ledger): A, B, C, D1, E, F, G-derived, N.
- **Problem A:** `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` Unchanged.
- No change is recommended.

## Author decision needed

None.

## Remaining open step

As in r1, three steps remain for (vi):
1. **Derive H_S′ in B's proper-time scheme.** This needs:
   - the curvature-part bound CΛ²/ℓ, with the 1_{R_ε} pairing limit;
   - the half-space bound CΛ³.
2. **H_T** at the tangency points.
3. **Differentiability** of the replica data along the T_w families.

Beyond (vi), Problem A also needs:
- b₂ ≠ 0;
- b_J = 0;
- the state change at fixed cut;
- several modes and second order;
- nonconstant backgrounds;
- the electric centre;
- route (a)/(b) of the Problem A item.

**Ledger wording:** as proposed in review-r1, which already uses "does not by itself exclude".

## Special instructions for the gatekeeper

- **r2 check scope.** Confirm that `diff_r1_r2.txt` shows exactly Fixes A–D and no other payload change. Then re-verify the PRE/INS/POST hashes and the cert line.
- **(iv) must still not be read as deriving H_S or closing (vi).** The Fix B sentence states a different order in |b| under a different hypothesis. It is not a correction of 209.
- **Integrator.** Use the same full anchor and `replace(anchor, payload+anchor, 1)`. Check POST 59c058c91ba33917e3c1006ea6f0ef8bf90e58a1 / 1679841 B, then run `scripts/build_check.py`.
