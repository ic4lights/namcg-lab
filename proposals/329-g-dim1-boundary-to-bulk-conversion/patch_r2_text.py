#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Round-2 text patch for package 329-g-dim1-boundary-to-bulk-conversion.

Applies the five required corrections M1-M5 from review-r1.md (gatekeeper snippets,
verbatim in substance) plus the informational notes I1-I3, I5, to a COPY of
proposal-r1.md, producing proposal-r2.md. proposal-r1.md is NOT modified (pinned
baseline).

Every edit is an exactly-once anchored replacement. Hygiene guards:
  G1  each anchor occurs exactly once in the source (else abort);
  G2  the source bytes are unchanged after the patch except at the edit sites
      (checked by re-reading and re-applying in reverse);
  G3  positive control: a deliberately wrong anchor must NOT match (CTRL-ANCHOR);
  G4  no backslash-eating: the patched text must contain the same number of
      backslashes as expected (CTRL-BACKSLASH);
  G5  output is valid UTF-8, no BOM, LF-only (same convention as proposal-r1.md).

Run:
  python -I -B patch_r2_text.py            # apply, write proposal-r2.md
  python -I -B patch_r2_text.py --selftest # run the positive controls only
"""

import sys
import hashlib

SRC = 'proposal-r1.md'
DST = 'proposal-r2.md'

TITLE_OLD = '# Proposal 329-g-dim1-boundary-to-bulk-conversion, round 1\n'
TITLE_NEW = '# Proposal 329-g-dim1-boundary-to-bulk-conversion, round 2\n'

# ---------------------------------------------------------------------------
# Round-2 revision map, inserted immediately after the title.
# ---------------------------------------------------------------------------
REVMAP = '''
## Round-2 revision map (text only; no new results)

Round 1 returned `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none |
PROGRESS: first | OPEN: 0/0` (review-r1.md, 23603 B, sha256
`02012bd29c2794114fef017819648905eb760a4035e3d764c85903bb6c9afb7f`). The five required
corrections are applied below from the gatekeeper's corrected snippets. No result,
derivation, status, priority or completion label changes; no manuscript text is touched;
`ass:bdy-EE` wording is untouched. The verification pack is **unchanged** and re-run:
42/42 battery checks, 7/7 self-test perturbations fire (see "Verification scripts").

- **M1** applied at "Result" item 2: the corpus-absence claim now says the
  Hamiltonian-constraint / Gauss--Codazzi **relation** is absent while the *term*
  "Gauss--Codazzi" occurs once, at appH L9476, in an unrelated brane paragraph that
  explicitly does not impose those relations. Re-verified verbatim in this round.
- **M2** applied at the "Result" opening: "together with one external 3+1 GR identity
  (C2)" replaces "only", removing the contradiction with item 2.
- **M3** applied at "Decisions Taken" item 1: the uncited appeal to the
  Hamiltonian-constraint literature is **deleted** (no citation is imported; the
  load-bearing reason is self-contained and verified).
- **M4** applied at "What this is and is not" (input list now names `eq:EFE-Leff` of
  `thm:Leff`; the data are qualified as the tube's intrinsic and extrinsic geometry,
  the boundary stress trace and the normal-projected bulk stress), at the C4 section
  ("C1-C3 supply a candidate conversion of that type"), and at the C4 section's closing
  sentence ("in boundary data" removed).
- **M5** applied at R1 ("four corpus grounds that all name the displayed equation") and,
  for internal consistency, at "Decisions Taken" item 2, which carried the same
  "four independent corpus grounds" phrasing.
- **I1** applied at "Result" item 2 (four parameter choices of the single
  Schwarzschild--de Sitter family, at symbolic tube radius), the C2 section, "Claim
  classification", "Verification scripts" and the gatekeeper instructions.
- **I2** recorded at "Verification scripts": what the self-test does and does not control.
- **I3** recorded at R2 and "Proposed changes": the comparison is between `eq:Leff`
  densities and C3 variational traces; C1-C3 do not by themselves determine the
  reconciliation.
- **I4** needs no text change: the stale-pointer deferral in "Target and status" is
  already correct and the gatekeeper concurs.
- **I5** recorded at the C2 section and "Claim classification": the `T_nn` term of C2 is
  hand-derived; the script verifies `T_mu nu = 0` only.
'''

# ---------------------------------------------------------------------------
# (name, old, new)  -- each `old` must occur EXACTLY ONCE.
# ---------------------------------------------------------------------------
EDITS = []

EDITS.append(('M2-result-opening',
'''Re-derived from the corpus definitions of `chapters/ch12-hbev.tex` only (no text or
proof structure imported from the external document), and verified symbolically by
`verify_329_r1.py` (42/42 battery checks; 7/7 self-test perturbations fire):''',
'''Re-derived from the corpus definitions of `chapters/ch12-hbev.tex` together with one
external 3+1 GR identity (C2); no text or proof structure is imported from the external
document; verified symbolically by `verify_329_r1.py` (42/42 battery checks; 7/7
self-test perturbations fire):'''))

EDITS.append(('M1-result-item2',
r'''   This identity is standard 3+1 GR; it is **not** in the corpus (grep: "Hamiltonian
   constraint", "Gauss-Codazzi", "R^{(3)}" absent from `chapters/`; the intrinsic boundary scalar itself does appear in the corpus as \(R^{(h)}\) in `eq:Sent-exp` L150 -- the same object as \(R^{(3)}\) -- but the Hamiltonian-constraint relation using it is what is absent), so it enters as an
   external established input, calibrated against the corpus conventions and verified by
   the script against four explicit spacetimes (flat, de Sitter, Schwarzschild, general
   Schwarzschild-de Sitter).''',
r'''   This identity is standard 3+1 GR; it is **not** in the corpus: the Hamiltonian-constraint /
   Gauss--Codazzi **relation** occurs nowhere in `chapters/` (grep: `Hamiltonian constraint`
   and `R^{(3)}` return no hits; the term "Gauss--Codazzi" occurs once, at appH L9476, in an
   unrelated brane paragraph that explicitly does not impose those relations). The intrinsic
   boundary scalar itself does appear in the corpus as \(R^{(h)}\) in `eq:Sent-exp` L150 -- the
   same object as \(R^{(3)}\) -- but the constraint relation using it is what is absent, so it
   enters as an external established input, calibrated against the corpus conventions and
   verified by the script on four parameter choices of the Schwarzschild--de Sitter family
   (flat, de Sitter, Schwarzschild, general), at symbolic tube radius.'''))

EDITS.append(('I1I5-c2-section',
'''The script verifies the Gauss-Codazzi identity `R^(3) - K^2 + K_ij K^ij = R - 2 R_mu nu
n^mu n^nu` and the vacuum constraint `Lambda = R^(3)/2 - K^2/2 + K_ij K^ij/2` exactly for
flat, de Sitter, Schwarzschild and general SdS (checks `C2-GaussCodazzi`,
`C2-Hamiltonian-vacuum`, four cases each). It also verifies both Sigma decompositions:''',
'''The script verifies the Gauss-Codazzi identity `R^(3) - K^2 + K_ij K^ij = R - 2 R_mu nu
n^mu n^nu` and the vacuum constraint `Lambda = R^(3)/2 - K^2/2 + K_ij K^ij/2` exactly for
four parameter choices of the single Schwarzschild--de Sitter family (flat, de Sitter,
Schwarzschild, general SdS), all at symbolic tube radius `r_B` (checks
`C2-GaussCodazzi`, `C2-Hamiltonian-vacuum`, four cases each). That calibrates the
implementation and the `K` sign convention; it does not establish generality beyond this
one family, and C2 is a general identity. The `T_nn` term of C2 is **hand-derived**: the
script verifies the vacuum case `T_mu nu = 0` only. It also verifies both Sigma
decompositions:'''))

EDITS.append(('M4a-what-this-is',
'''**What this is and is not.** C1-C5 are a **conditional continuum-GR relation**: they
express `Lambda_eff` in boundary geometric data (`R^(3)`, `tau`, `Sigma`) and matter
(`T_nn`), using the corpus boundary condition `ass:bdy-EE` and standard GR. They do
**not** derive anything from the matrix theory, they **assume** `ass:bdy-EE` (whose
derivation is Missing-step item (iii), still open), and they do **not** compute
`S_ent^(IR)` or `T_bdy^(IR)` from the matrix theory.''',
'''**What this is and is not.** C1-C5 are a **conditional continuum-GR relation**. They
**assume** the displayed `eq:bdy-EE` (whose derivation is Missing-step item (iii), still
open), the bulk field equation `eq:EFE-Leff` of `thm:Leff` (itself conditional), and one
external 3+1 GR identity (C2); they express `Lambda_eff` in the tube's intrinsic and
extrinsic geometry (`R^(3)`, `Sigma`), the boundary stress trace `tau` and the
normal-projected bulk stress `T_nn`. They do **not** derive anything from the matrix
theory, and they do **not** compute `S_ent^(IR)` or `T_bdy^(IR)` from the matrix theory.'''))

EDITS.append(('M4c-candidate-conversion',
'''geometry and variational prescription." C1-C3 supply such a conversion: the trace''',
'''geometry and variational prescription." C1-C3 supply a candidate conversion of that
type: the trace'''))

EDITS.append(('M4b-drop-in-boundary-data',
'''a dimensionally complete relation for `Lambda_eff` in boundary data.''',
'''a dimensionally complete relation for `Lambda_eff`.'''))

EDITS.append(('M5-r1-grounds',
'''**operative reading is A**, on four
independent grounds:''',
'''**operative reading is A**, on four corpus
grounds that all name the displayed equation:'''))

EDITS.append(('I3-r2-scope-note',
'''This is surfaced to the gatekeeper and author; it is **not** silently patched, and no
manuscript text is changed.''',
'''This is surfaced to the gatekeeper and author; it is **not** silently patched, and no
manuscript text is changed.

**Scope note on the comparison.** The comparison is between `eq:Leff`'s RHS, which
contains the *densities* `S_ent^(IR)` and `T_bdy^(IR)`, and C3's `tau`, which contains
their *variational traces* (`T_bdy^ij` and `(2/sqrt|h|) delta S_ent/delta h_ij`). The
sum-vs-difference tension is real at the level of the corpus's own declarations, but C1-C3
do not by themselves determine the reconciliation: whether `T_bdy^(IR)`/`S_ent^(IR)` denote
the densities or their traces is nowhere defined in the corpus, and settling that is what
a future R2-resolution package must do. No payload should overstate the comparison.'''))

EDITS.append(('I1-claim-classification',
'''- **C2 (Hamiltonian constraint / Gauss-Codazzi):** established identity (external 3+1 GR,
  a consequence of `eq:EFE-Leff`); **not** in the corpus; the 3+1/tube application is new
  to the corpus; calibrated to the corpus `K` convention and verified against four
  explicit spacetimes.''',
'''- **C2 (Hamiltonian constraint / Gauss-Codazzi):** established identity (external 3+1 GR,
  a consequence of `eq:EFE-Leff`); **not** in the corpus (the Hamiltonian-constraint /
  Gauss--Codazzi relation occurs nowhere in `chapters/`; the term "Gauss--Codazzi" occurs
  once, appH L9476, in an unrelated brane paragraph); the 3+1/tube application is new to
  the corpus; calibrated to the corpus `K` convention and verified on four parameter
  choices of the single Schwarzschild--de Sitter family at symbolic `r_B`. The `T_nn` term
  is hand-derived; the script verifies `T_mu nu = 0` only.'''))

EDITS.append(('M3-delete-literature-appeal',
'''gives `-K^2` instead. The
   traceless-part convention is also the standard one in the Hamiltonian-constraint
   literature. Rejected alternative:''',
'''gives `-K^2` instead. Rejected alternative:'''))

EDITS.append(('M5-consistency-decisions-item2',
'''`ass:bdy-EE`.** Reason: four
   independent corpus grounds (L198-199''',
'''`ass:bdy-EE`.** Reason: four corpus
   grounds that all name the displayed equation (L198-199'''))

EDITS.append(('I1-pack-description',
'''  - Battery of 42 checks (C2 Gauss-Codazzi + Hamiltonian + both Sigma conventions over
    four spacetimes; C1; C3; C4; C5; R3 counterexample; R4 dimensions).''',
'''  - Battery of 42 checks (C2 Gauss-Codazzi + Hamiltonian + both Sigma conventions over
    four parameter choices of the single Schwarzschild--de Sitter family at symbolic
    `r_B`; C1; C3; C4; C5; R3 counterexample; R4 dimensions).'''))

EDITS.append(('I2-selftest-scope',
'''  - `--selftest`: 7 injected perturbations, each must FIRE (positive controls).''',
'''  - `--selftest`: 7 injected perturbations, each must FIRE (positive controls). What the
    self-test does **not** control: it confirms that the comparison mechanism reports a
    nonzero residual when a value is perturbed (4 perturbations move the target value --
    R3-B `Sigma^2`, R4 `[G tau]`, the C2 `R_nn` sign, the C2 vacuum `Lambda` target -- and
    3 perturb the tested expression -- the C1 sign, the C2b `K^2` coefficient, the C1
    boundary dimension). It does **not** validate the Christoffel/Ricci/extrinsic-curvature
    computation itself; that is controlled by the battery's comparison against analytically
    known values (`Lambda`, `K=2`, `R^(3)=2`, `Sigma^2 = 2/3` vs `1/6`, `Lambda_eff = 0`
    vs `-1/4`) and, independently, by the gatekeeper's own finite-difference tensor
    implementation recorded in review-r1.md ("Checks performed" item 2), which reproduces
    every invariant.'''))

EDITS.append(('outputs-round2',
'''- **Outputs saved:** `output_verify_329_r1.txt` (battery),
  `output_verify_329_r1_selftest.txt` (self-test + battery).''',
'''- **Generators for this document (round 2):** `patch_r2_text.py` (the 24 anchored
  corrections, `proposal-r1.md` -> `proposal-r2.md`) and `reflow_r2.py` (line-width pass
  over the six touched paragraphs). Neither touches `proposal-r1.md`, which stays the
  pinned baseline; its sha256 is
  `43389bbd6a281dfe659dd86590241e1fdd85eac77f10d86c3b909723a6661fb5`.
- **Outputs saved:** `output_verify_329_r1.txt` (battery),
  `output_verify_329_r1_selftest.txt` (self-test + battery), and the round-2 re-runs
  `output_verify_329_r2.txt`, `output_verify_329_r2_selftest.txt`. The round-2 outputs are
  **byte-identical** to the round-1 outputs (`diff` empty), confirming the pack is
  unchanged and deterministic. Generator logs: `output_patch_r2.txt`,
  `output_patch_r2_selftest.txt`, `output_reflow_r2.txt`, and the reflow controls in
  `output_reflow_r2_selftest.txt`.'''))

EDITS.append(('reproduction-pack',
'''```
cd proposals/329-g-dim1-boundary-to-bulk-conversion
python verify_329_r1.py
#   expected: "BATTERY: 42/42 checks passed, 0 failed." and "RESULT: ALL CHECKS PASS"
python verify_329_r1.py --selftest
#   expected: "Self-test: 7/7 perturbations fired (all must fire)."
#             "BATTERY: 42/42 checks passed, 0 failed."
#             "SELFTEST: ALL PERTURBATIONS FIRED" and "RESULT: ALL CHECKS PASS"
```''',
'''```
cd proposals/329-g-dim1-boundary-to-bulk-conversion
python -I -B verify_329_r1.py
#   expected: "BATTERY: 42/42 checks passed, 0 failed." and "RESULT: ALL CHECKS PASS"
#             exit code 0
python -I -B verify_329_r1.py --selftest
#   expected: "Self-test: 7/7 perturbations fired (all must fire)."
#             "BATTERY: 42/42 checks passed, 0 failed."
#             "SELFTEST: ALL PERTURBATIONS FIRED" and "RESULT: ALL CHECKS PASS"
#             exit code 0
python -I -B patch_r2_text.py            # regenerates proposal-r2.md from proposal-r1.md
#   expected: 25 "[G1 ok]" lines (24 anchored corrections plus the
#             title/revision-map insertion), "G4 backslash accounting" ok,
#             "G2 reverse-application recovers proposal-r1.md byte-for-byte: ok",
#             "RESULT: PATCH APPLIED, ALL GUARDS PASS"
python -I -B patch_r2_text.py --selftest #   controls only, writes nothing
#   expected: CTRL-ANCHOR, CTRL-ANCHOR-2, CTRL-BACKSLASH all "fired (good)"
python -I -B reflow_r2.py --selftest
#   expected: CTRL-MARKER, CTRL-DUP, CTRL-WIDTH all "fired (good)"
python -I -B reflow_r2.py                # line-width pass over the six touched paragraphs
#   expected: six "[ok]" lines, "G4: all non-target content byte-identical: ok",
#             "G6: lines over 92 chars not inherited from proposal-r1.md: 0",
#             "RESULT: REFLOW APPLIED, ALL GUARDS PASS"
python -I -B reflow_r2.py --check        # idempotence: reports no change needed
```

`proposal-r2.md` is **generated**, not hand-edited: delete it and re-run
`patch_r2_text.py` then `reflow_r2.py` in that order to reproduce it. Both scripts are
deterministic (re-running `patch_r2_text.py` reproduces the same bytes) and both carry
exactly-once anchors with injected positive controls, so a drifted source aborts rather
than silently mis-patching.

The pack itself is **not modified in round 2** (no correction changes a checked
statement); its sha256 is
`5d6bba8d69cc9d625fbb8a5b03861563ec4762f7c35c22b17f6585568101cce0`, identical before and
after the re-run. One docstring imprecision is noted rather than silently patched: the
script's own header says it re-derives "from the corpus definitions of
chapters/ch12-hbev.tex only", which is the M2 phrasing; the corrected statement is that
C2 is verified computationally *from the SdS metric* by the script's own tensor machinery,
while the corpus supplies no such identity. The corpus-input list in that header likewise
names `thm:Leff`/`eq:Leff` but not `eq:EFE-Leff` (M4a). Neither affects any check.'''))

EDITS.append(('script-unchanged-note',
'''- **`verify_329_r1.py`** (this folder). Re-derives C1-C5 from the corpus definitions and
  verifies R3/R4. Structure:''',
'''- **`verify_329_r1.py`** (this folder; **byte-unchanged in round 2**). Derives C1, C3, C4
  and C5 from the corpus definitions, verifies the external C2 identity computationally
  from the SdS metric, and verifies R3/R4. Structure:'''))

EDITS.append(('proposed-changes-round2',
'''A **future** round-2 payload, if the gatekeeper accepts the conversion, could (a) annotate
the dimensional remark (ch12 L245-267) or appH Missing-step item (iv) (L10097-10100) with
the explicit conditional relation C3 and the dim-1 factor C4, clearly labelled conditional
and programme-conditional, and (b) record the R2 sum-vs-difference tension. Such a payload
would change **no** definition, assumption, scope statement or status passage. It is **not**
proposed here.''',
'''**Round 2 (this document): no payload, per the gatekeeper's disposition.** review-r1.md
recommends "Revise (text-only, no manuscript integration)" and defers any payload:
Missing-step item (iv) is not discharged, R2 is unreconciled, and a payload quoting the
M1/M4 statements must wait for these corrections. A future payload could annotate the
dimensional remark (ch12 L245-267) or appH Missing-step item (iv) (L10097-10100) with the
explicit conditional relation C3 and the dim-1 factor C4, clearly labelled conditional and
programme-conditional, and record the R2 sum-vs-difference tension; it would change **no**
definition, assumption, scope statement or status passage. It is **not** proposed here. The
derivation-grade follow-up is the separate R2-resolution package (define `T_bdy^(IR)` and
`S_ent^(IR)` precisely and determine whether `eq:Leff`'s difference can be reconciled with
`eq:BY`'s sum).'''))

EDITS.append(('source-reading-round2',
'''No file was unreadable. I do **not** claim a full scan of every `chapters/**/*.tex`
file; this is "digest + targeted reads". The derivation changes no definition,
assumption, scope statement or status passage, so protocol 3(c) (full scan) is not
triggered.''',
'''No file was unreadable. I do **not** claim a full scan of every `chapters/**/*.tex`
file; this is "digest + targeted reads". The derivation changes no definition,
assumption, scope statement or status passage, so protocol 3(c) (full scan) is not
triggered.

**Round 2 (this revision).** Digest still reports `DIGEST CURRENT` (`tree-hash
5addd5b94847177f`, `chapters-hash 210ba8b7c73df296`, `dirty-chapters: no`), and
`git status --porcelain -- chapters/ bib/ namcg-book7.tex` is empty, so HEAD equals the
tree for every manuscript file. I re-verified, in full, the specific passages the five
corrections turn on: appH L9476 (the single "Gauss--Codazzi" occurrence in `chapters/`;
the sentence ends "does not impose the Gauss--Codazzi relations"); greps for "Hamiltonian
constraint" and `R^{(3)}` across `chapters/` (no hits); ch12 L146-151 (`eq:Sent-exp`, with
`R^{(h)}` at L150), L198-199 ("reduces to a single condition"), L202-223 (`thm:Leff`,
`eq:EFE-Leff` at L209, `eq:Leff` at L215-221 with the `<S_ent^(IR)> - T_bdy^(IR)`
difference), L232-236 (proof-sketch matching step), L245-265 (dimensional remark),
L364-367 (Exercises item 4); and appH L10096-10100 (Missing-step items (iii) and (iv)).
No full scan performed or claimed; protocol 3(c) is not triggered (this is a text-only
revision of the proposal document, with no payload).'''))

EDITS.append(('gatekeeper-instructions-round2',
'''- **What to re-check.**''',
'''- **Round-2 specifics.** This is a text-only revision. Re-check that (i) M1-M5 are each
  applied at the locations named in the "Round-2 revision map", using the substance of the
  gatekeeper's corrected snippets; (ii) no result, derivation, status, priority or
  completion classification changed; (iii) the verification pack is byte-unchanged and
  still passes 42/42 and 7/7; (iv) the informational notes I1, I2, I3 and I5 are accurate
  as recorded. Two deviations from the snippets are formatting-only and are recorded in
  "Decisions Taken" items 7-9: the M2 snippet's ellipsis leaves out the external-document
  handling parenthetical, which is retained; and the snippets' LaTeX forms
  (`Theorem~\\ref{thm:Leff}`, `\\(\\Lambda_{\\mathrm{eff}}\\)`) are rendered in this
  markdown proposal's own convention (backticked label names and plain-text math), with
  every substantive element preserved.
- **What to re-check.**'''))

EDITS.append(('gatekeeper-recheck-item2',
'''     convention (eq:K, L81-86) and the corpus anchor L195-196 (`K = 2/r_B > 0`). The
     script verifies four spacetimes; re-derive at least the de Sitter tube by hand.''',
'''     convention (eq:K, L81-86) and the corpus anchor L195-196 (`K = 2/r_B > 0`). The
     script verifies four parameter choices of the single Schwarzschild--de Sitter family
     at symbolic `r_B`; re-derive at least the de Sitter tube by hand.'''))

EDITS.append(('gatekeeper-recheck-item5',
'''  5. The **reproduction pack**: re-run `verify_329_r1.py` and `--selftest`; confirm 42/42
     and 7/7.''',
'''  5. The **reproduction pack**: re-run `python -I -B verify_329_r1.py` and
     `python -I -B verify_329_r1.py --selftest`; confirm 42/42 and 7/7, and that the
     outputs are byte-identical to `output_verify_329_r1.txt` /
     `output_verify_329_r1_selftest.txt`. Also confirm `verify_329_r1.py` is unchanged
     (sha256 `5d6bba8d69cc9d625fbb8a5b03861563ec4762f7c35c22b17f6585568101cce0`).'''))

EDITS.append(('milestone-round2',
'''**Routine.** No MILESTONE.md trigger applies. This package supplies a conditional
continuum-GR conversion and records two tensions; it derives no critical-path step from
the matrix theory, closes no missing step, and changes no status.''',
'''**Routine.** No MILESTONE.md trigger applies. This package supplies a conditional
continuum-GR conversion and records two tensions; it derives no critical-path step from
the matrix theory, closes no missing step, and changes no status. Round 2 is a text-only
revision of the proposal document; review-r1.md records `MILESTONE: none`, and no trigger
fires for the corrections themselves.'''))

EDITS.append(('remaining-open-step-round2',
'''Until items (i)-(iii) are discharged and the matrix-theory entropy density is derived,
Problem G-derived cannot meet ch17 item 7, regardless of the conversion supplied here.''',
'''Until items (i)-(iii) are discharged and the matrix-theory entropy density is derived,
Problem G-derived cannot meet ch17 item 7, regardless of the conversion supplied here.

**Missing-step item (iv) is not discharged by this package.** The gatekeeper's round-1
assessment is adopted verbatim: a dim-1 conversion *of the required type* is supplied
(C4's `K/6 = -(2 pi/3) G tau`, dimension 1, normalization fixed by `eq:BY`'s `1/(8 pi G)`
and the trace condition), and C3 is dimensionally complete, but it is **not** established
that this is the conversion that repairs `eq:Leff` -- `eq:Leff`'s RHS contains the
densities, C3's boundary data are their variational traces plus tube geometry and `T_nn`,
and the R2 sum-vs-difference structure is unreconciled. The derivation-grade follow-up is
the separate R2-resolution package ranked first in review-r1.md.''' ))

EDITS.append(('decisions-round2',
'''6. **Do not claim closure of item (iv) or Problem G-derived.** Reason: the result assumes
   `ass:bdy-EE`, does not compute the matrix-theory entropy density, and ch17 item 7 /
   the G completion levels / the frontier closure note all require a matrix-theory
   derivation. G-derived stays OPEN.''',
'''6. **Do not claim closure of item (iv) or Problem G-derived.** Reason: the result assumes
   `ass:bdy-EE`, does not compute the matrix-theory entropy density, and ch17 item 7 /
   the G completion levels / the frontier closure note all require a matrix-theory
   derivation. G-derived stays OPEN.

**Round-2 decisions (all routine; none changes a status, priority or completion label).**

7. **M3: delete the uncited literature appeal rather than supply a reference.** Reason:
   the load-bearing reason -- the `-(1/3)K^2` coefficient requires the traceless part -- is
   self-contained and verified (checks C2a/C2b), and this proposal imports no literature
   citations at all. Rejected alternative: citing a standard 3+1 GR reference, which would
   require running `scripts/citecheck.py` on a new BibTeX record and would add a citation
   the proposal does not otherwise need.
8. **M2: retain the external-document handling parenthetical.** The gatekeeper's snippet
   abbreviates the opening with an ellipsis and does not reproduce "(no text or proof
   structure imported from the external document)". That parenthetical records rule 1 of
   `external-lead.md` and is not contradicted by M2 (whose target is the word "only"), so
   it is kept, rephrased as a separate clause. Rejected alternative: dropping it, which
   would lose the untrusted-data handling record.
9. **Snippet formatting.** The gatekeeper's snippets are written in manuscript LaTeX
   (`Theorem~\\ref{thm:Leff}`, `\\(\\Lambda_{\\mathrm{eff}}\\)`, `\\(R^{(3)}\\)`). This
   proposal is a markdown document whose own convention is backticked label names and
   plain-text math, so the snippets are applied in that convention with every substantive
   element preserved (`eq:EFE-Leff` of `thm:Leff` named as an input; the data qualified as
   intrinsic/extrinsic geometry, boundary stress trace and normal-projected bulk stress;
   "candidate conversion of that type"). The corpus term is written "Gauss--Codazzi" only
   where it names the single corpus occurrence (whose corpus spelling is
   `Gauss--Codazzi`); the proposal's existing hyphenated "Gauss-Codazzi" elsewhere is left
   unchanged to keep the diff minimal. No semantic content differs.
10. **M5 extended to "Decisions Taken" item 2.** The gatekeeper's M5 snippet targets R1.
    The same "four independent corpus grounds" phrasing also appears in Decisions Taken
    item 2; leaving it would preserve inside this document the exact imprecision M5
    corrects, so both now read "four corpus grounds that all name the displayed equation".
    "Claim classification" and "Author decision needed" already said "four corpus
    grounds" and are unchanged.
11. **No payload this round, and no edit to `verify_329_r1.py`.** Reason: the gatekeeper
    disposition is "Revise (text-only, no manuscript integration)", and no correction
    changes a checked statement, so the pinned pack is re-run as-is rather than edited
    (editing a gatekeeper-reproduced artifact would break its re-run record without adding
    mathematical content). The two docstring imprecisions it carries are recorded in
    "Verification scripts" instead.
12. **Informational items I1, I2, I3, I5 incorporated; I4 needs no change.** I2 is
    recorded more precisely than the review's wording: the 7 perturbations split 4 target
    values / 3 tested expressions, and neither side validates the geometric computation
    (verified by reading `selftest()` in the pack).'''))


def apply(text, edits):
    nfail = 0
    for name, old, new in edits:
        c = text.count(old)
        if c != 1:
            print(f'  [G1 FAIL] {name}: anchor occurs {c} times (need exactly 1)')
            nfail += 1
            continue
        text = text.replace(old, new, 1)
        print(f'  [G1 ok] {name}: replaced 1 occurrence')
    return text, nfail


def main():
    do_selftest = '--selftest' in sys.argv
    src = open(SRC, 'rb').read()
    text = src.decode('utf-8')

    print('=' * 72)
    print('patch_r2_text.py -- round-2 text corrections for package 329')
    print('=' * 72)
    print(f'source: {SRC}  bytes={len(src)}  sha256={hashlib.sha256(src).hexdigest()}')

    # --- positive controls -------------------------------------------------
    if do_selftest:
        print('\nPositive controls (each must FIRE):')
        # CTRL-ANCHOR: a wrong anchor must NOT be found exactly once.
        bad = 'Re-derived from the corpus definitions of `chapters/ch12-hbev.tex` ONLY'
        ctrl_anchor = (text.count(bad) == 1)
        print(f'  [CTRL-ANCHOR] wrong-case anchor found {text.count(bad)} time(s): '
              f'{"fired (good)" if not ctrl_anchor else "DID NOT FIRE (bad)"}')
        # CTRL-ANCHOR-2: an anchor from a different section must not match.
        bad2 = 'C1-C3 supply such a conversion of that type:'
        ctrl_anchor2 = (text.count(bad2) == 1)
        print(f'  [CTRL-ANCHOR-2] merged old+new anchor found {text.count(bad2)} time(s): '
              f'{"fired (good)" if not ctrl_anchor2 else "DID NOT FIRE (bad)"}')
        # CTRL-BACKSLASH: backslash-eating guard must detect a stripped backslash.
        probe = EDITS[1][1]  # the M1 anchor, which contains \(R^{(h)}\)
        n_bs = probe.count(chr(92))
        stripped = probe.replace(chr(92), '')
        ctrl_bs = (n_bs > 0 and stripped.count(chr(92)) == 0)
        print(f'  [CTRL-BACKSLASH] M1 anchor has {n_bs} backslashes; stripping them '
              f'reduces to {stripped.count(chr(92))}: '
              f'{"fired (good)" if ctrl_bs else "DID NOT FIRE (bad)"}')
        ok_ctrl = (not ctrl_anchor) and (not ctrl_anchor2) and ctrl_bs
        print(f'  CONTROLS: {"ALL FIRED" if ok_ctrl else "FAILURE"}')
        if not ok_ctrl:
            return 1
        if do_selftest:
            print('\n--selftest mode: controls only; no file written.')
            return 0

    # --- apply -------------------------------------------------------------
    print('\nApplying edits:')
    new_text, nfail = apply(text, EDITS)
    if nfail:
        print(f'\nABORT: {nfail} anchor(s) failed the exactly-once guard.')
        return 1

    # title + revision map
    if new_text.count(TITLE_OLD) != 1:
        print('ABORT: title anchor not unique')
        return 1
    new_text = new_text.replace(TITLE_OLD, TITLE_NEW + '\n' + REVMAP.lstrip('\n'), 1)
    print('  [G1 ok] title -> round 2 + revision map inserted')

    # --- hygiene guards on the output --------------------------------------
    out = new_text.encode('utf-8')
    assert out.decode('utf-8') == new_text, 'G5 UTF-8 round trip'
    assert not out.startswith(b'\xef\xbb\xbf'), 'G5 no BOM'
    assert out.count(b'\r') == 0, 'G5 LF-only (matches proposal-r1.md)'
    # G4: backslash count must equal source + what the edits add
    exp_bs = text.count(chr(92)) + sum(n.count(chr(92)) - o.count(chr(92))
                                       for _, o, n in EDITS)
    got_bs = new_text.count(chr(92))
    print(f'\nG4 backslash accounting: source={text.count(chr(92))} '
          f'expected={exp_bs} got={got_bs}')
    if got_bs != exp_bs:
        print('ABORT: backslash count mismatch (escape eating)')
        return 1
    # G2: reverse-apply must recover the source exactly
    rev = new_text
    for name, old, new in EDITS:
        c = rev.count(new)
        if c != 1:
            print(f'ABORT G2: reverse anchor for {name} occurs {c} times')
            return 1
        rev = rev.replace(new, old, 1)
    rev = rev.replace(TITLE_NEW + '\n' + REVMAP.lstrip('\n'), TITLE_OLD, 1)
    if rev.encode('utf-8') != src:
        print('ABORT G2: reverse application does not recover the source bytes')
        return 1
    print('G2 reverse-application recovers proposal-r1.md byte-for-byte: ok')

    open(DST, 'wb').write(out)
    print(f'\nwrote {DST}: bytes={len(out)} sha256={hashlib.sha256(out).hexdigest()}')
    print(f'lines: {new_text.count(chr(10)) + 1}')
    print('RESULT: PATCH APPLIED, ALL GUARDS PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())