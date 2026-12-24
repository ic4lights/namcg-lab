# JOURNAL item 267 (researcher, r1)

## Checkpoint 1 (reads done)
- Read: F4 (266 review r1/r2), scout R1, ch06 in full, ch07 L120-330 + 436-452, appB L110-170 + head, appH use sites
  (2742, 3618-3700 moment lemma, 4100-4120, 4171-4196, 4400-4406), ch01 L260-272.
- Error sites: ch06 L161, L173 (text "O(ell^3) remainder"), L228, L246, L399; ch07 L192, L217, L269; appB L142.
- appH L3669 already states int_D zeta X dV = (4pi/15) l^4 X(p) + O(l^6) (unlabelled; item 266) and L2742 the
  fixed-volume area expansion -(2pi/15) l^4 R_Pi - (pi/105) l^6 Delta R_Pi + O(l^8): consistent with even steps.
- Plan: replace +O(l^3) by +O(l^6) with one scoping paragraph after eq:first-law (parity argument; non-conformal
  caveat with Jacobson2016 (existing key) + CGM if body-verified); prop:ward wording; ch07 proof repaired via
  boosted diamonds + leading l^4 coefficient; appB sentence.
- Side observation (not edited): ch06 L170 / appB L145 "exact only for free fields in Rindler space" understates BW.

## Checkpoint 2 (literature + plan fixed)
- Jacobson 1505.04753 (= key Jacobson2016, PRL 116 201101) body read via pdftotext (scratchpad copy):
  eq.(7) dA|_V = -Omega_{d-2} l^d/(d^2-1) G00; eq.(19) conformal dK; eq.(21) scalar X conjecture; text after (21):
  "in general X may carry l dependence and can dominate at small l"; "(21) refers only to the expectation value,
  and only to lowest order in the radius of the ball"; discussion: "neglected terms of order l/Lcurv".
- Decision: cite only Jacobson2016 (existing key); no CGM/Speranza in text (not body-verified by me) -> no new BibTeX.
- New label eq:ball-moment (checked free). ch07 proof repaired via axis u + polarization; axis-independent scalar
  term removed by comparing two axes (traceless T).
- Observation (no edit): ch06 eq:vol-exp "1/3 R" coefficient looks wrong (true -(4pi l^5/15)(R_Sigma/6)); flag only.

## Checkpoint 3 (payload built)
- orders_check.py ALL PASS (22 lines). make_payload_r1.py GENERATOR OK; 11 edits; 241 controls fired, 0 dead.
- POST ch06 063d762f... 22561 B; ch07 55eb989d... 20684 B; appB 0ad481d1... 8887 B. Next: cert.

## Checkpoint 4 (done)
- cert_r1.out: CERT PASS (0 undefined, 0 overfull, 625 pages, probes 1/1/1). citecheck Jacobson2016 on bib copy:
  NO-IDENTIFIER (existing entry has no DOI); arXiv abs confirms PRL 116 201101, DOI 10.1103/PhysRevLett.116.201101.
- proposal-r1.md written. Observations O1 (BW wording), O2 (eq:vol-exp 1/3 coefficient), O3 (bib identifiers).

# r2 (researcher)
- review-r1: ACCEPT WITH REQUIRED REVISIONS (F1 major tier, F2 minor; F3-F6, R1-R8 routed).
- make_payload_r2.py derives edits_r2.txt from edits_r1.txt + the 3 review snippets; GENERATOR R2 OK, 244 fired / 0 dead.
- POST ch06 54ae3e86... 22842 B; ch07 95524cc0... 20739 B; appB 0ad481d1... 8887 B (== r1). Matches gatekeeper test build.
- cert_r2.out CERT PASS (first attempt failed only on a TeX-source probe; replaced). proposal-r2.md written.
