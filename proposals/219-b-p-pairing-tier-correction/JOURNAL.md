# JOURNAL 219-b-p-pairing-tier-correction

Item 219, M3 / PRIOR-CLAIM-ERROR replace-type correction (review 218-r1 P1; review 217-r1 m3).

## State (2026-12-14, round 1): COMPLETE, submitted
- PRE pin: appH 6d3f5fcc7065e53bec982651106bb991ba56c1a0, 1,334,514 B (live tree matched at write time).
- POST pin: b3f1f3d8f267f0e9820619c6d46afbd43a4f77ee, 1,335,240 B (+726 B); changed lines 2701, 2708, 2715, 2717, 2748, 2907 only.
- Edits E1-E6: see splice-r1.txt / proposal-r1.md edit table.
- Scripts run, all PASS: edit219_r1.py (-> appH-spliced-r1.tex, splice-r1.txt), test_pins_r1.py, cert219_r1.py (out-of-repo, scratchpad c219; trees removed).
- Cert: rc [0,0,0,0], 571 pp, 0 undefined, 0 multiply defined, 0 overfull (max 0.000pt), 9/9 new probes present, 4/4 old probes absent, absent-probe control FIRED.
- Probe note: E2 new wording straddles a PDF page break after "integral over" (p. 322/323); probe shortened accordingly.

## Resumption
- If live appH sha1 != PRE pin when integrating: re-run edit219_r1.py only after updating PRE pin; every old string is asserted exactly once, so anchors re-verify mechanically.
- Round 2 (if requested): write edit219_r2.py / proposal-r2.md; do not overwrite r1 files.

## State (2026-12-14, round 2): COMPLETE, submitted
- Review 219-r1: ACCEPT WITH REQUIRED REVISIONS (provisional on full scan). Findings 1 (E4 split) and 2 (L2922 "here") applied verbatim.
- PRE pin unchanged and re-hashed: 6d3f5fcc7065e53bec982651106bb991ba56c1a0, 1,334,514 B.
- POST pin r2: c3c1be54ee170af1ac6170a4666a02143a440f48, 1,335,270 B (+756 B), 6721 lines; changed lines 2701, 2708, 2715, 2717, 2721, 2748, 2907, 2922.
- Edits E1, E2, E3, E4a, E4b, E5, E6, E7 (E1-E3, E5, E6 byte-identical to r1).
- Scripts (r2 names, r1 files untouched), all PASS: edit219_r2.py, test_pins_r2.py, cert219_r2.py (scratchpad c219r2; trees removed; 0 overfull, 0 undefined, 11/11 new probes exactly once, 7/7 old probes absent, controls FIRED).
- Next: gatekeeper r2 review + 3(a)/3(c) split-pass full scan.
