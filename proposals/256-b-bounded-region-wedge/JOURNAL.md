# Item 256 journal (researcher, round 1)

## Checkpoint 1 (sources read)
- PRE appH sha1 880697581c5247a78c67c0dae838c3fc061cb2df (live, verified); DIGEST CURRENT (dirty tree).
- Read: appH L2196-2704 (B ledger, items 252-255), L3089-3110, L3186, L3226, L3487-3633; ch06 ass:EE, def:allowed,
  eq:first-law(-zero); ch07 eq:deltaA / eq:deltaA-G; ch17 L650-710; 255 proposal r1/r2, review r2 (K1-K6);
  frontier recommended_next_target_post255; scout S5.
- Bib has Jacobson2016, Solodukhin2011.

## Plan (route chosen)
- Relax K2 by taking bounded regions = small G-geodesic balls in a reflection slice (ass:EE's own diamonds,
  relational via G built from Theta; no new core definition), and Gbar-balls fixed in the chart (= Poisson
  symbol of a spectral projector of commuting coordinate functions X^1, (X^3)^2+(X^4)^2).
- Key identities to verify (sympy, generic varpi):
  (I1) dG = -(F wbar + wbar F), F = d varpi; tau = Thetabar^{de}F_{de} = -2 drho/rho.
  (I2) Ric1_ab = 1/2 d_a d_b tau + 1/2 (K^T wbar - wbar K)_ab, K_ab = d_a J_b, J_b = Gbar^{cd} d_d F_{bc}.
  (I3) R1 = box tau; R3_slice(x2=0) = box tau - 2 th1^2 d2^2 tau + 2 th1 d1 J2.
  (I4) linear YM eom about constant block <=> J = 0.
  (I5) geodesic/coordinate ball: dA|_V = -(2pi/15) l^4 R3(p) + c l^6 Lap R3(p) + ...
  (I6) converse: Ric1 = 0 on tau=0 <=> sym(wbar grad J)=0 <=> J = 0 (Fourier, decaying).
  (I7) cubic term: only totally antisym C enters; constant block solves tree eom only if C=0 (4 matrices).

## Checkpoint 2 (verification green)
- verify256.py A (29 PASS), B, C, D, E all PASS; check_frakJ.py PASS (linearised frakJ = E identically).
- Key exact results: Ric1 = 1/2 dd tau - sym(wbar grad J), J_nu = wbar_{a nu} frakJ1^a; R1 = box tau;
  R3(x2-slice) = box tau - th1^2 d2^2 tau - 2 d1 frakJ1^1; dA|_V = -(2pi/15) l^4 R3(p) - (pi/105) l^6 Lap R3(p) + ...
  for geodesic AND chart balls; on-shell drho=0 examples (Weyl != 0) give dA|_V = 0 identically; off-shell teeth nonzero.
- Corrected two slips during the run (R3 coefficient of d2^2 tau is -th1^2, not -2th1^2; E = +J Thetabar).
- Next: payload text + generator via payload_kit, cert, proposal-r1.md.

## Checkpoint 3 (payload certified)
- payload_r1_crlf.tex sha1 bf5278ba040ee2ab35608992d3af952e0635fce7, 8508 B, 94 CRLF; POST 811d4b36... 1,441,105 B;
  anchor PRE L2705 -> POST L2799. Kit guards CLEAN, all CTRL fired; CERT PASS (0 undefined, 0 Overfull > 2pt);
  QUOTE-CHECK PASS (23 quotes, 4 controls). All verify parts re-run from final script (A29 B14 C6 D6 E43 PASS).
- Next: write proposal-r1.md.

## Checkpoint 4 (proposal written)
- proposal-r1.md written; check_C3.py (proposal-only observation) PASS. Live appH still 88069758... (unchanged).
- Done for round 1; awaiting gatekeeper.

# Round 2
- Applied F1-F5 verbatim (make_src_r2.py; source re-wrap only). Rivelles2003 entry (bib_payload_r2.bib) citecheck VERIFIED.
- gen_payload_256_r2.py PASS (single-cite and review-wording guards). appH POST 9cc220aa... 1,441,707 B; bib POST 79a2d7dc... 42,924 B.
- CERT PASS with both spliced files; QUOTE-CHECK r2 PASS (25/6). proposal-r2.md written.
