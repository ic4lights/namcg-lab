VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
Both pointers are accurate, placed correctly and mechanically clean. I accept the researcher's departure from the ledger wording in E1 (decision D1), but E1's second clause is still not exact: it drops "for the Gaussian measure" from the item-219 no-go, and it uses another undefined term, "algebra maps". Two small, byte-level revisions fix this.

## Source reading
I did a full scan under rules 3(a) and 3(c), using the established carry-forward protocol.

- **Manifest.** I hashed 31 files (all `chapters/**/*.tex` plus `bib/namcg.bib`) into `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk310-manifest.txt` and compared them with `scratch/gk305-manifest.txt`.
- **Carried forward.** 28 chapter files have hashes identical to gk305, so they are carried forward unchanged (they have been in the scanned state since gk304/gk305). These are every `chapters/**/*.tex` file except appH and ch03.
- **Backups checked before diffing.** `scratch/integ305-backup/.../appH` is 8cab784b… and `.../ch03` is 97f4fd9c…, both as stated. The bib was not in gk305. Its backup `scratch/integ308-backup/bib/namcg.bib` (44e884db…, 46313 B) has the same content as `HEAD` (`git diff HEAD` shows the same single hunk). No mismatch, so no fallback scan of a whole file was needed.
- **Deltas, read in full with difflib:**
  - **appH**, 8cab784b → cce7586e, 6 hunks:
    - item 218 pointers at L34, L49 and L58, and the General-sector exception at L78–99;
    - item 218's route-(a) obligation (Φ) in the Missing step (L3291–3294);
    - item 219 (L3148–3193), item 220 (L3195–3244) and item 221 (L3246–3285).
  - **ch03**, 97f4fd9c → b6998ecd: one hunk at the eq:Smatrix weight (item 218, part 3).
  - **bib**: one addition, `Widder1941` (item 220).
- **Extra targeted reads (full):**
  - appH L1–115 (ledger label, free/Poisson lemma, General sector) and L3111–3326 (items 217–221, Missing step, ledger label for B).
  - appH L6712–6728 (the whole paragraph on the conjugate of the half-space state).
  - Other OS/reflection-positivity passages: L6442–6490, L7895–7903, L8054–8095, L10418–10432.
  - Ledger entries 214–221 and review 306-r1 F3.
- **Live statuses quoted verbatim:**
  - A: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
  - B: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."

## Claim under review
These are pointer-only edits to appH with PRE cce7586e…/1763474:

- **E1** appends to the scope sentence of B's paragraph on the conjugate of the half-space state. The append records two things:
  - item 219's positivity of the whole Gaussian measure for a scalar at the constant block;
  - item 219's no-go for affine maps that leave S₂ invariant.
- **E2** adds a sentence to the free/Poisson lemma: in item 217's class, item 219 derives the reconstruction input from the matrix measure, and the time-zero/wedge equality remains an input.

Problems affected:
- Problem A: Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.
- Problem B: Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.

## Checks performed
- **PRE re-hash:** cce7586ee4d57aabb47937097453e931017d7786 / 1763474, matching the ledger's item-221 POST.
- **Generator** `make_payload_r1.py` re-run: rc 0. Its output is byte-identical to `make_payload_r1.out` once EOL is normalised, and the proposal files are unchanged by hash.
- **`payload_kit.py selftest`:** SELFTEST PASS, 23 controls fired.
- **Independent splice (my own script):**
  - Each anchor occurs once.
  - E1 is c8a92786…/588 B and E2 is cb3ddf52…/384 B.
  - POST is 61e9460dbbcfc409c3aae1747ef8f07217ed2042 / 1764446, byte-equal to `appH-microscopic-proofs-spliced-r1.tex`.
  - No bare LF or bare CR.
  - The 17 Status/Priority/Completion lines are identical before and after.
  - The `\ref{sec:status-A}` backslash survives.
- **Cert re-run** in an out-of-repo scratchpad: CERT PASS.
  - Return codes [0,0,0,0]; 0 undefined, 0 multiply defined, 0 bibtex warnings.
  - 0 Overfull boxes; 698 pages; each probe found exactly once.
  - The `git diff --check` control fired, and the scratch trees were removed.
- **Fidelity against the item-219 text:** I read L3171–3175 (reflection positivity of the whole Gaussian measure, and "that input therefore follows from the matrix measure through ϱ … the equality of the time-zero and wedge algebras remains an input"), L3179–3188 (the no-go and its class) and L3190–3193 (scope).
- **Class match for E2:** item 217's scope sentence (L3143: constant block, one scalar outside the connection sector, Gaussian order apart from the quartic symmetry) equals item 219's (L3190). E2's "In the same class" is therefore correct.

## Findings

**R1. Severity: minor (required).**
- *Location:* E1, clause 2, "…is both a reflection positive pairing of a half-space and a symmetry of the quartic term".
- *Finding:* L3188 reads "both a reflection positive pairing of a half-space **for the Gaussian measure** and a symmetry of the quartic term". E1 drops the measure, so a reader can take "reflection positive" to refer to the full (interacting) matrix measure.
- *Reason:* item 219 proves only that Gaussian reflection positivity and quartic invariance cannot hold together. Reflection positivity of the full measure is neither shown nor implied. The proposal says it restores L3188's hypotheses "verbatim", but this qualifier is missing. This is the same defect class as 306-r1 F1, which was also a dropped hypothesis.
- *Required action:* insert "for the Gaussian measure" after "of a half-space", regenerate, and re-pin the hashes and the cert.

**R2. Severity: minor (required, bundled with R1).**
- *Location:* E1, "for maps that are not algebra maps".
- *Finding:* "algebra map" has 0 hits in `chapters/`. It is the same kind of undefined term the proposal rightly rejects in "point-map class". The neighbouring text uses "automorphism or anti-automorphism" (L6715, L3181).
- *Required action:* replace it with "for maps that are neither automorphisms nor anti-automorphisms of the matrix algebra". This is a restriction to a subset; the L3188 no-go covers it, since L3188 covers the whole S₂-invariant affine class.

**Ruling on D1 (the departure from the ledger wording).** I accept the deviation.
- The ledger's "in the point-map class, none is also a symmetry of the quartic term" uses a term found nowhere in the manuscript.
- Read literally, the ledger clause drops the S₂-invariance hypothesis and the conjunction with being a reflection-positive pairing. The researcher's replacement correctly restores both. The class extension "also when composed with conjugation and an orthogonal map of the component index" matches L3187–3188.
- "the Gaussian part of the weight" is an acceptable B-local rendering of S₂.
- "that paragraph" is unambiguous: it is the only paragraph named in the sentence, and "the statement on the matrix algebra" is a statement, not a paragraph.
- Clause 1 (verbatim from the ledger) is acceptable in B's Gaussian-order scope. B's reconstruction is explicitly "from the Euclidean Gaussian measure of the background" (L6725). The clause says "a reflection of the fluctuations", not "of the matrix integral", and clause 2 records that the reflection is no quartic symmetry. On scalars, ϱ is B's pairing class with L = 1; B says the three pairings agree on scalars.

**E2: no finding.**
- It is accurate: same class, one scalar, Gaussian order through the class, and the time-zero/wedge equality is kept as an input.
- "one of those inputs" binds to "the inputs stated there" in the preceding sentence.
- "below" is correct: L3148 comes after L72.
- It does not mention ass:dictionary, which is correct.
- The following sentences ("Mutual information follows…"; the lemma's closer) read on unchanged.

**Cross-file findings from the scan: none blocking.**
- Items 218–221 are mutually consistent:
  - Item 221: "the pole at \(P^2>0\) recorded in the preceding paragraph for \(\lvert q\rvert^2<x_+\) has no counterpart". This matches item 220's finite-c window, and item 221's planar-counterterm limit restores that window.
  - Item 219's orientation sentence matches item 218's ch03 text "This fixes the convention of the weight and does not supply the sign required by Assumption~\ref{ass:dictionary}". It also matches L3153: "the sign recorded in the paragraph on the overall sign … is not fixed by it".
  - The Missing-step (Φ) obligation matches author decision A-302-2.
- L8089 and L10426 ("the Euclidean measures … fail the positivity of [OS] on the invariant polynomial algebra at finite N") concern a different reflection (θ on the time index) and a different algebra (the finite-N invariant algebra) from item 219's ϱ on the fluctuations about the constant block, which "is not a configuration of finite matrices" (L3154). There is no contradiction, and the proposal's decision not to add a pointer there is correct.
- ch17 contains no reconstruction or reflection text, so no ch17 edit is owed.
- I found no stale passage created by items 218–221 beyond the two this package fixes.

## Scope of what is established
- Nothing new is derived; this is pointer bookkeeping.
- E1 records item 219's exact within-class results in B's scope sentence: reflection positivity of the whole Gaussian measure for a scalar at the constant block, and the bounded no-go for affine S₂-invariant maps (with conjugation and orthogonal index maps).
- E2 records that, in item 217's class, input (i) of item 217 is matrix-derived at the Gaussian order.
- Still open and unchanged:
  - Problem A: reconstruction beyond the Gaussian order (item 221's relaxations H1, H2, H4, H3, H7), the time-zero/wedge equality, and nonconstant backgrounds.
  - Problem B: the Dirac and connection sectors, nonconstant backgrounds, and the replica identification.
- Both problems remain OPEN and PROGRAMME CONDITIONAL. No label change.

## Recommended disposition
Revise: an r2 that makes R1 and R2 only, with a regenerated payload, re-pinned hashes and a re-run cert. E2 and its bytes (cb3ddf52…/384 B) stay unchanged. The r2 gatekeeper needs to re-check only the E1 bytes, the POST pin and the cert; the full-scan attestation above carries forward if appH PRE is still cce7586e….

## Corrected snippet
This adds no new physics and no assumptions. The E1 inserted text, mid-line with no CRLF, would read:

```latex
, except at the constant block, where for a scalar component the paragraph on a reflection of the Gaussian fluctuation measure in Section~\ref{sec:status-A} gives the positivity of the whole Gaussian measure under a reflection of the fluctuations built from the matrices; for maps that are neither automorphisms nor anti-automorphisms of the matrix algebra, that paragraph records that no affine map of the chart that leaves the Gaussian part of the weight invariant, also when composed with conjugation and an orthogonal map of the component index, is both a reflection positive pairing of a half-space for the Gaussian measure and a symmetry of the quartic term
```

The researcher must recompute the INS and POST hashes and confirm 0 Overfull boxes above 2pt in the r2 cert.

Files:
- Journal: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\310-ab-positivity-pointer-corrections\review-journal-r1.md`
- Manifest: `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk310-manifest.txt`
