# JOURNAL 262-b-hlambda-regulator (round 1)

## Checkpoint 1 (reading done)
- Pins: appH sha1 d640b42b36822b3ae781e6cddc87a0b2e0d53c1e, bib 184f5bf78fc2629cce5652ed874ceb6d59ee7423; DIGEST CURRENT (dirty tree).
- Read: appH L2196-2330, L2705-3292 (items 256-261 in full), ch03 L95-135 (eq:LUV-def), ch08 L60-90 (eq:s-limits),
  appH L7295-7320 (regularised trace / exit (i)), ch17 L645-712, ledger ## 257-261, review-258-r2 tail,
  review-261-r1 tail, scout 20261222-0443, frontier post261 head.
- Route chosen: R1 (MI-regularised area functional on the Jordan cut at constant G-separation) with R2 as the
  negative control (commutation lemma: no finite mode cutoff commutes with 1_D(J), Paley-Wiener) and a matrix-basis
  block MI test (number basis of the Moyal plane).
- Key derivation idea: the one-loop replica MI combination T^A+T^B-T^{AB} is exponentially small for s << delta^2
  (finite propagation speed), so its proper-time integral needs no lower limit: H_Lambda is not used.
  Planar frozen model: I = kappa A_G/delta_G^2 exactly (linear map + scaling). delta^{-1} term killed by the
  rotation by pi about the shell midplane (swaps the two branch planes). Lift: tangential g -> delta A_G,
  normal g -> change of delta_G (cancelled when the shell has constant G-width).
- Planned scripts: mi_radial_262.py (3+1 radial lattice: flat kappa, no R/delta term, anisotropic lift teeth,
  E-independence), moyal_disc_mi_262.py (block S extensive vs block MI area law at fixed G-separation),
  teeth_symbolic_262.py (Theta-magnitude width counterexample, linear-map invariance).

## Checkpoint 2 (radial numerics done)
- mi_radial_262.py / .out: 9 PASS. kappa_lattice = 0.00514 at delta_eff = d - 1.13 (spread 1.3%, power -1.999);
  no R/delta term for the symmetric shell (beta/(alpha d) ~ -0.01), teeth asym -> -1; anisotropic lift ratio
  0.4594..0.4560 vs predicted A_G/delta_G^2 0.4624 (area-only 0.7225, chart 1); E changes the delta^-2 coefficient
  by -0.96% vs metric teeth -53.8% (pred -53.76%); E-change is O(log delta) (CMT m^2 log m structure).
- Next: moyal_disc_mi_262.py (number-basis Moyal plane: block S extensive vs block MI at fixed G-separation).

## Checkpoint 3
- radial: 8 PASS lines (C1, C1b, C1c, C1 sym, C2, C3, C4, C4-teeth) - correction of the count in checkpoint 2.
- teeth_symbolic_262.py: ALL PASS (S1 Theta-tied width teeth dI/I = -(t1^2-t2^2)/(t1^2+t2^2) eps; S2 tangential
  identity; S3 frozen planar first variation; S4 commutator norms ~0.5, control 0; S5 monodromy symmetry).
- CMT 1412.6522 body-verified (scout's extracted text, sec. 2 eq. (6), "coefficients of the mutual information are
  physical for all powers", "will not be the same as ... heat kernel", "only even powers of eps appear").
- Item 258 disc chain = 1/4 of the theta=1/2 Moyal Laplacian -> its mu^2=0.01 is mu^2=0.04 here (E1 cross-check).
- Running: moyal_disc_mi_262.py (full), planar_regulator_262.py (full). Next: payload draft.

## Checkpoint 4
- payload_src_r1.tex drafted (placeholders NUM* for numerics); to fix: replace o(delta^-1) by \dotsb + "terms of
  dimension two"; IR mass sentence (CMT eq. 12, d=4: only k/eps^2 and m^2 log m); radial wording.
- bib-insert-r1-crlf.bib (CasiniMazzitelliTeste2015, no issue number) citecheck VERIFIED on a scratch copy.
- planar_regulator_262.py r1 run FAILED P2/P3 (transverse grid too coarse for p ~ 1/delta); reworked with a
  pmax = 12/d Gauss-Legendre polar quadrature; rerunning (bg b87sehw93). Moyal full run bg b25as26c3.

## Checkpoint 5
- moyal_disc_mi_262.out: 5 PASS (L0 Laplacian; E1 reproduces item-258 S/M 0.443/0.451/0.456 with mu^2 -> 0.04;
  E2 perimeter slopes 0.971/0.941/0.913; E3 dev 19%->7%->2-4%; E3b block <= comm).
- planar_regulator_262.out: 3 PASS (S differs 39.4%, MI 0.12%/0.04%; matched-gap cross-check vs radial 0.38/0.40%).
- gen_payload_262.py: all guards/controls fired; INS 4aa98034... 8969 B 94 CRLF; POST 8d706ebe... 1493997 B;
  bib POST 4f000883... 44044 B. CERT PASS (615 pp, 0 undefined, 0 overfull).
- Next: proposal-r1.md.
## Checkpoint 6: proposal-r1.md written; gen 23 CTRL + 11 XCTRL fired, 0 DEAD; CERT PASS. Round 1 complete.

# Round 2
## Checkpoint 7: review-r1 (ACCEPT WITH REQUIRED REVISIONS) read; F1-F4 snippets applied verbatim, F5 kappa->kappa_I (7 sites), F6 IR wording.
- payload_src_r2.tex; gen_payload_262_r2.py (r1 generator untouched): 23 CTRL + 6 BCTRL + 15 XCTRL fired.
- INS 11c59211aac5b90e10d5b20b72597bddde21f379 9552 B CRLF=101; POST a373d096cac373a8f8bcaadccb796261187f07da 1494580 B.
- quotecheck_r2.py: 5 snippets x1, 5 withdrawn r1 wordings x0 (teeth on r1 payload), POST independent equal; bib POST 4f000883 44044 B.
- CERT PASS (615 pp, 0 undefined, Overfull 0); citecheck VERIFIED. Next: proposal-r2.md.
- quotecheck_r2.py updated (proposal block == source), sha1 5dd1b651...; proposal-r2.md written. Round 2 complete.
