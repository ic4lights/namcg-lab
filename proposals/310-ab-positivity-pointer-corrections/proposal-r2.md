# Proposal 310-ab-positivity-pointer-corrections, round 2

## Result

This round makes only the two revisions required by review 310-r1 (verdict AWRR, findings R1 and R2). Both are minor and both are in E1. The package is otherwise unchanged from r1 (proposed ordinal 222): two pointer-only in-line edits to `chapters/appH-microscopic-proofs.tex`, with no new mathematics, no removed text and no label change.

- **R1 (addressed).** E1 now reads "a reflection positive pairing of a half-space for the Gaussian measure", matching the item-219 no-go (appH L3188) exactly. It can no longer be read as a statement about the interacting measure.
- **R2 (addressed).** The undefined term "for maps that are not algebra maps" is replaced by "for maps that are neither automorphisms nor anti-automorphisms of the matrix algebra", the manuscript's own terminology (L3181, L6715). This narrows the clause to a subset of the S_2-invariant affine class that L3188 covers.

The E1 inserted text is the review's "Corrected snippet", byte for byte; the generator asserts this against `review-r1.md`. E2 is byte-identical to r1.

## Target and status

The targets are unchanged from r1, and the statuses below were re-read in review 310-r1:

- **Problem A:** Status OPEN; Priority CRITICAL PATH for the matrix-derived label; Completion PROGRAMME CONDITIONAL.
- **Problem B:** Status OPEN; Priority CRITICAL PATH; Completion PROGRAMME CONDITIONAL.

Classification: PROGRAMME-CONDITIONAL (pointers only).

## Source reading

Digest + targeted reads. The appH PRE was re-hashed: cce7586ee4d57aabb47937097453e931017d7786 / 1763474, the same PRE as r1. Per the review, the r1 full-scan attestation carries forward because the PRE is unchanged.

## Research and reasoning

There is no new reasoning. The fidelity arguments of r1, as accepted in review 310-r1 (ruling on D1, and "E2: no finding"), still hold. The R1 qualifier restores the remaining L3188 hypothesis. The R2 wording uses the terms of L3181 and L6715, and the class it names lies inside L3188's affine S_2-invariant class.

## Claim classification

These are unchanged from r1:

- E1, clause 1: an established within-class result (item 219), recorded as a pointer.
- E1, clause 2: an established bounded no-go (item 219), with its full hypotheses (S_2-invariant affine maps, also composed with conjugation and an orthogonal index map; reflection positivity for the Gaussian measure).
- E2: established at Gaussian order in the item-217 class. The time-zero/wedge equality is recorded as remaining an input (unresolved).

## Proposed changes

Both edits are in `chapters/appH-microscopic-proofs.tex`. The anchors are the same as in r1, and each occurs once in the PRE.

**E1** (PRE L6727, Problem B paragraph on the conjugate of the half-space state). The text is inserted mid-line, with no CRLF, between "...by the statement on the matrix algebra" and ". The statement on the matrix algebra is for maps acting affinely". All existing text is kept. The inserted text is 663 B with sha1 c17ce28bef75fd01cf40310094204be49bab15e5 (file `edit_E1_add_r2.tex`):

```latex
, except at the constant block, where for a scalar component the paragraph on a reflection of the Gaussian fluctuation measure in Section~\ref{sec:status-A} gives the positivity of the whole Gaussian measure under a reflection of the fluctuations built from the matrices; for maps that are neither automorphisms nor anti-automorphisms of the matrix algebra, that paragraph records that no affine map of the chart that leaves the Gaussian part of the weight invariant, also when composed with conjugation and an orthogonal map of the component index, is both a reflection positive pairing of a half-space for the Gaussian measure and a symmetry of the quartic term
```

**E2** (after PRE L71, free/Poisson lemma of Problem A). This edit is byte-identical to r1: cb3ddf5270607dcb65bca8b5a74c5f1e9d82417e / 384 B (file `edit_E2_add_r2.tex`, equal to `edit_E2_add_r1.tex`).

Only `sec:status-A` is referenced, and that label exists. No other stale passage was found.

## Verification scripts

- `make_payload_r2.py` is derived from r1; the diff is in `diff_r1_r2.txt`. It keeps every r1 guard and control. It adds:
  - an assertion that E1 equals the review-r1 corrected snippet;
  - an assertion that E2 is byte-identical to r1 (sha1 and length, and a byte comparison with `edit_E2_add_r1.tex`);
  - the forbidden phrases "algebra maps" and "point-map class" in the scope MUSTNOT list (controls x8), plus explicit r2 guards, each with its own positive control;
  - the required phrases "of a half-space for the Gaussian measure" and "neither automorphisms nor anti-automorphisms of the matrix algebra" in MUST (controls x8), plus an explicit required-phrase guard with a control.
- `make_payload_r2.out` is the generator output, rc 0.
- `cert-r2.log` is the compile certificate.
- `diff_r1_r2.txt` holds the r1-to-r2 diffs: a word diff of E1, a byte comparison of E2, the spliced-file diff (one line) and the generator diff.

Reproduction pack, run from the repo root:

```
python proposals/310-ab-positivity-pointer-corrections/make_payload_r2.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/310-ab-positivity-pointer-corrections/appH-microscopic-proofs-spliced-r2.tex --probe "except at the constant block, where for a scalar component" --probe "In the same class, the reconstruction of the free field" --probe "anti-automorphisms of the matrix algebra"
```

Expected invariant output:

```
PRE re-hash: OK (cce7586ee4d57aabb47937097453e931017d7786 / 1763474)
E1 == review-r1 "Corrected snippet" byte-for-byte: OK (663 B)
E2 byte-identical to r1 (cb3ddf5270607dcb65bca8b5a74c5f1e9d82417e / 384 B): OK
payload guards: CLEAN            (E1 line and E2; 20 kit CTRL-FIRED each)
POST recomputed by slicing equal: True
backslash-command delta PRE->POST: {'\\ref': 1}
guard scope-content: CLEAN (8 required, 8 forbidden)
CTRL-FIRED forbidden "algebra maps" (r1 wording restored)
CTRL-FIRED forbidden "point-map class"
CTRL-FIRED required "of a half-space for the Gaussian measure" (r1 wording restored)
E1 INS sha1 c17ce28bef75fd01cf40310094204be49bab15e5  663 B
E2 INS sha1 cb3ddf5270607dcb65bca8b5a74c5f1e9d82417e  384 B
POST  sha1 99bd293b43734dbf8b7f8dcf63206918473fe5f7  1764521 B
CERT: rc=[0, 0, 0, 0]; 0 undefined / 0 multiply defined; bibtex Warning-- 0;
      Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 698 pages; probes 1/1/1;
      git diff --check rc=0, control FIRED; scratch trees removed: True; CERT PASS
```

POST = PRE + 663 + 384 = 1764521 B.

## Decisions Taken

R1 and R2 were adopted exactly as the review prescribed. No alternative was taken.

## Milestone assessment

Routine.

## Status-label recommendation

None. A and B stay OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

This is unchanged from r1, as listed in review 310-r1 "Scope of what is established":

- **Problem A:** reconstruction beyond Gaussian order (item 221 relaxations H1, H2, H4, H3, H7), the time-zero/wedge equality, and nonconstant backgrounds.
- **Problem B:** the Dirac and connection sectors, nonconstant backgrounds, and the replica identification.

## Special instructions for the gatekeeper

Re-check only these:

- the E1 bytes against your corrected snippet;
- that E2 is unchanged;
- the POST pin;
- the cert.

Do not assert reflection positivity of the interacting matrix measure, and do not assert any derivation of `ass:dictionary`.
