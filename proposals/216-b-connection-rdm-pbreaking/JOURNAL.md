# Item 216 journal (B.nonblock-h2-mixed-connection-rdm-pbreaking, round 1)

## 2026-12-14 start
- PRE live appH sha1 6568bdcf5f51afcecc49497d348196b3a91af7e6, 1,309,428 B (verified). DIGEST CURRENT (dirty tree).
- Read: digest; appH B ledger + Missing step (L2199-2258); L2414-2440 (replicas sigma_per/cmp/fs);
  L2661-2905 (items 165 radial block, rotation-covariant/P, DtN, Gauss edge, edge integral, 202/207, 211, 215);
  Presentation A operators L4989-5060; ch17 L115-137, L640-735; ledger ## 211, ## 215; reviews 215-r1 (avenue 3),
  215-r2 (avenues); frontier edge (pointer); SME scout Routes 2, 3, 7 (leads only, unused as sources).
- Wording discrepancy: review-215-r2 avenue 5 calls "H2" what the payload/ledger give as the FIRST hypothesis
  (H1 = replica partition function along P-breaking directions = cover background integral). Use payload wording.

## plan (math)
- Lemma (exact, first order): doubled data d_- = c_e + eps c_o; ell_n P- and R_pi-invariant on the cover;
  ell_n[d_-] - ell_n[c] = ell_n[eps c_{--}] (only P-odd AND R_pi-odd part). R_pi-even directions (all
  rotation-invariant ones): H1 holds at every n, every proper-time limit, all orders. bg = (true_- + true_+)/2.
- Selection rule (under locality L): C = ell_n[eps c_--] is odd under total inversion I = R_pi R_pi^Sigma
  (eps odd), jets have I-parity (-1)^dim for Laplace-type tensor-fibre coefficients => only odd-dimension terms:
  no LUV^2, no log. Bosonic sectors only (Clifford odd-rank breaks the parity count).
- Checks: sym216.py (NAMCG operator invariances, rotation-invariant P-breaking Y/X witness, (--) data exist);
  lattice216.py (lemma, average identity, teeth, failing control with P-breaking background).

## results (2026-12-14)
- sym216.py SYM216 PASS 27/27 (320 s wall; needs the 10-min cap). Background (rho, T1, T2) invariant under P,
  R_pi, rotations for general Functions F(r^2), b(x3,x4); witness (rotation-invariant, delta rho = 0, P-odd dT2 != 0,
  Y-density 2 d3 v, D[X] = recorded, != 0); (M) R_pi-odd delta rho = 0 direction with nonzero dim-1 (-,-) data.
- lattice216.py LATTICE216 PASS 40/40 seeds 216 and 90731 (L1-L6, C1, C2). L6 (R_pi-oddness) added after the
  first run.
- payload_src_r1.tex written with Write; two byte-level edits (sentence order on H1/H2; 'not zero in general' ->
  'not zero on the lattice cover below'). Final SRC e76f080b.../8216 B; INS 750863e1.../8239 B/22 CRLF;
  POST d05ab87b.../1,317,667 B; anchor PRE L2906 / POST L2928; payload POST L2906-2927; closer 13 -> 14.
- make216_r1.py PASS (kit selftest 23 CTRL; guards; content pins 20; overclaim CTRL). test_pins_r1.py ALL PINS
  VERIFIED. cert216_r1.py: first run on the pre-edit POST failed only on a probe ('the mean of those of the two
  states' not found in PDF text); probe replaced; re-run PASS (0 overfull, 0 undefined, 567 pp). Re-running for
  the final POST.
- proposal-r1.md is built by build_proposal216_r1.py from proposal-r1.template.md.
- cert216_r1.py re-run on final POST d05ab87b: CERT216-R1 PASS (567 pp, overfull 0, undefined 0, closer 14 PDF = source).
- proposal-r1.md built; latex block == payload_src_r1.tex. DONE round 1 (awaiting gatekeeper). chapters/ untouched (appH = PRE 6568bdcf).

## 2026-12-14 round 2 (review-r1: ACCEPT WITH REQUIRED REVISIONS, OPEN 0/2)
- PRE re-hashed 6568bdcf.../1,309,428 B (= pin). Snippets M1 (+m2), M2 (+m3), m1 re-derived: no error; used verbatim.
- Downstream consistency with corrected L (normalised l_n - n l_1, ln s at d=2, finite part outside): D1 'The difference
  therefore has' -> 'The combination l_n[eps c--] - n l_1[eps c--] therefore has'; D2 'first-order data of rho_D' ->
  'first-order R'enyi data of rho_D'. Kept 'Terms of odd dimension ... finite term is not constrained' (consistent).
- edit216_r2.py (bytes([92]) placeholders; exactly-once; per-command counts; 0 control bytes; CTRLs) -> payload_src_r2.tex
  SRC e59910bd7009e5ced350ccd4823b8d937bd5eb62 / 8463 B; backslashes 417 -> 440. payload_r1_r2.diff saved.
- make216_r2.py PASS (26 content pins; 10 replaced-wording guards, CTRL on r1 payload); INS 2a294cc3.../8486 B/22 CRLF;
  POST a3865d5627f1a11570622a5d6f652ca6f6ad0bd4 / 1,317,914 B; anchor PRE L2906; payload POST L2906-2927; closer 13 -> 14.
- test_pins_r2.py ALL PINS VERIFIED. cert216_r2.py CERT216-R2 PASS (567 pp, 0 overfull, 0 undefined, 11 new probes
  absent from live chapters and once in PDF, replaced r1 wording 0 in PDF).
- m4: L6 described as a linearity consequence (proposal only). m5: ledger note for orchestrator.
- sym216.py / lattice216.py unchanged, not re-run. proposal-r2.md built by build_proposal216_r2.py (latex block == SRC).
  chapters/ untouched. DONE round 2.
