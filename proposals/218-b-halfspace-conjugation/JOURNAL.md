# JOURNAL 218-b-halfspace-conjugation (researcher, round 1)

- 2026-12-14 start. PRE appH sha1 30fc1acf7da877a93f1a4fdc0c39f9015a86a272, 1,325,185 B (re-hashed, matches).
- Read: digest; appH L2199-2240 (B ledger), L2686-2760 (215/DtN/area/Gauss/Pairing), L2900-2945 (216, 217, anchor);
  ch17 L115-140, L668-735; reviews 217-r1/r2; ch04 ass:lorentzian; appH L4225-4320 (Problem E, RP at N=2), L4085-4120
  (reflected form I on commuting backgrounds); L2346 (fermion content); L2501-2512 (Moser variables, A=a omega).
- Plan: (1) orientation lemma: no (anti)linear (anti)automorphism of the 4d Weyl algebra induces a single reflection
  (Pf identity) -> matrix symmetries do not fix the conjugation (bounded no-go, class stated);
  (2) gauge-covariance lemma: pairing a -> L(x) a(P2 x) maps pure gauge to pure gauge iff L = c Theta P2 Theta(P2 x)^{-1};
  radial block -> c P1 = P_* (c=+-1); = pullback of A; P maps the gauge generator to that of R_pi Theta;
  (3) OS: P_* lift Gamma_n = gamma_mu Theta^{mu 2}/|.| gives PSD Dirac reflected 2-pt form at constant block; field
  strengths PSD; teeth; (4) conditional conclusion under OS input (I).
- sym218.py: SYM218 PASS 48/48 (sym218-output.txt). Fixes during development: C5 abstract-lambda simplify -> explicit lambda;
  F2 square relation corrected (gamma5 Gamma_n S squares to Gamma_n S/|theta1|, traceless => indefinite); field-strength
  numerator is polynomial in p (no conj) before continuation p2 -> i omega.
- payload_src_r1.tex drafted; wording passes edit218_r1.py (5 edits), edit218_r1b.py (2 edits: normalisation-free
  eigenvalue wording; "with symbol").
- make218_r1.py: SRC 3238addefc1b4069ce12d9ab6dce6b6d2a2a58cc 8895 B; INS 41b01e1e6c725c3ab500bf9e2098c17b7521d18c 8913 B
  CRLF 17; POST b88485a5ce66ad554c06a8b445611ac9fd109fb3 1334098 B; anchor PRE L2943; closer 15 -> 16.
- test_pins_r1.py: ALL PINS VERIFIED. cert218_r1.py: CERT218-R1 PASS (0 undefined, 0 overfull, 571 pp, closer 16).
  (cert dev: dropped non-unique probe 'Consequence for'; NEG probes now required absent from the live book.)
- proposal-r1.md written. STATE: round 1 complete, awaiting gatekeeper. Resume: re-run the four scripts; all pinned.
- 2026-12-14 round 2 (review-r1: ACCEPT WITH REQUIRED REVISIONS | M3 | PRIOR-CLAIM-ERROR). Scope: payload only (N1-N4); P1 queued as item 219.
- PRE re-hashed 30fc1acf7da877a93f1a4fdc0c39f9015a86a272 (match). Both OS keys in bib (L760, L770).
- edit218_r2.py: N1a qualifier, N1b scope sentence, N2 two-key cite x2, N3 background measure, N4 matrix-integral clause; backslashes 409 -> 412 (Sigma +1).
- derive_make218_r2.py / derive_checks218_r2.py: r2 scripts derived from r1 by exactly-once replacements (first derive attempts failed on CRLF and on an r1-token filter matching 'Schrader19'; fixed, outputs saved).
- make218_r2.py: SRC 07124c93c583a8b30d8a1840e99f63839bce9cf3 9311 B; INS 22d438df9de1dcc710ce96a66146269a38d6652c 9329 B CRLF 17; POST 6d3f5fcc7065e53bec982651106bb991ba56c1a0 1334514 B; anchor PRE L2943; closer 15 -> 16.
- test_pins_r2.py ALL PINS VERIFIED; cert218_r2.py CERT218-R2 PASS (0 undefined, 0 overfull, 571 pp, 18 probes unique, closer 16); sym218 re-run PASS 48/48.
- proposal-r2.md written (payload block byte-identical to payload_src_r2.tex). STATE: round 2 complete, awaiting gatekeeper.
