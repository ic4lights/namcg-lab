# JOURNAL 260-b-hloc-perturbed-data (round 1)

- 2026-12-22 start. PRE appH dbfa6d127e668d5bc656860e80401b7c79dd1d72, bib 184f5bf78fc2629cce5652ed874ceb6d59ee7423 (verified). DIGEST CURRENT (dirty tree).
- Read: proposal 259 r2.
- Read in full: appH L2196-2320 (B entry, missing step), L2705-3125 (items 256-259), L4040-4075 (re-tiered L4059 sentence), L4237-4250 (jump-locality paragraph), ch17 L650-712, ledger ## 256-259, reviews 259 r1/r2, 257 r2, frontier target + overlap edge.
- Overlap edge B.stationarity-nonconstant-theta-ww-dagger-phi-j = zeroth-order nonconstant tree backgrounds (covariant Ricci identity, ww^dag=Phi(J), Jordan cut on rank-4 Weyl pair). Disjoint object; only the heat-trace-locality layer transfers. Not merged.
- PLAN: (1) exact first-order Duhamel/quadratic-form formula dT = -s int[(h^ij + w G^ij) D_ij + w d_s R + trE R] (+ connection: 0 at first order, traceless/symmetric kernel);
  (2) frozen moments: int D_ab = delta_ab/(2s) m0/(4 pi s), int D_mumu = -d_s int R = 0 (q_n = 0) => s^-1 coeff = m0 * (1/2 tr_par g)/(4 pi) = delta of area term, any g (normal-plane metric drops);
  (3) s^-1/2: parity R_pi (u->-u) kills Taylor-linear terms and K-linear parametrix terms; D_mu a = 0 by tangential reflection; kinked data -> 259 functional; s^-1 coefficient same delta A_G for all three readings.
  (4) numerics: 2D cone Bessel check of q_n=0; 4D FEM on cover of R^4 branched along S^2(R) (SO(3) modes) with nonconstant metric/weight; teeth: kinks (259 prediction), A-kink zero, wrong-area REF.
- verify_260_moments.py ALL PASS: int r_c = m0 (1e-14), s int D_mumu = 0 (q_n=0, <2e-13) n=2,3,1.5,0.55,5; s int D_rr = m0/2 = -s int D_chichi (cancellation); sympy: s^-1 coeff = m0 (tr_par g/2)/(4 pi s) - m0 trE/(4pi), normal & mixed blocks drop; CTRL-Q, CTRL-M fired.
- fem_sphere_260.py (4D, cover branched along S^2(1), NR32 NTH40 L44, ~37s/case): base D/sqrt s ~ -0.33..-0.35 const; smooth (F_Sigma=1.2, nonconstant A,B,C,F,w) Delta D/sqrt s = 0.163-0.164 const (no s^-1/2), T/(cA_G/4pi s) = 1.1553 vs C_flat mesh 1.1539 (perturbed area); wrong-area REF D=1.97..0.94 (tooth fires); smoothodd DeltaD ~ -0.002..-0.003 (0); kinka DeltaD 0.0013..0.0000 (nontrivial 0).
  kinks DeltaD = D - D_base: kinkw -0.196..-0.198 (pred -0.2155), kinkb -0.096..-0.099 (pred -0.1197), kinkf -0.083..-0.0995 (pred -0.1197); amp 0.4 linear (ratio 0.41). Mesh error ~ 9-30%: check refinement.
- NR44/NTH56: base D -0.0342..-0.0719; kinkf DeltaD -0.0944..-0.1037 (NR32 -0.0833..-0.0995) -> Richardson (h or h^2) -0.107..-0.124 vs pred -0.1197. kinkb+smooth NR44 running in bg (bck2m8qep).
- Decision: payload = one new paragraph before L3126 anchor; first-order Duhamel/form formula + frozen moments (q_n=0) + parity; plus one sentence nonperturbative scalar (rho const, E=0) via MV existence; no edit of L4059 (not false; avoid 3(c)).
- payload_src_r1.tex written; gen_payload_260.py PASS (kit guards CLEAN, all CTRL fired, 9 XCTRL fired); INS 698686f8 7902 B CRLF=90; POST 39470856 1478542 B. Next: cert, quote-check, proposal-r1.md.
- CERT PASS (611 pp, 0 undefined, Overfull 0). fem_summary_260.py ALL PASS (without smooth NR44 yet). kinkb NR44 -0.1014..-0.1002, extrap -0.1115 (pred -0.1197); kinkf extrap -0.1187.
- Next: wait smooth NR44 (bg), rerun summary -> fem_summary_260.out; write check_quoted_260.py; proposal-r1.md.
- smooth NR44 PASS (DeltaD/sqrt s 0.1641-0.1656). fem_summary ALL PASS; off-default moments ALL PASS; quote-check ALL OK (36 OK; CTRL2 fixed: earlier 'wrong' formula equalled the right one).
- proposal-r1.md written with full verbatim payload. Remaining: final consistency read, return.
- FINAL r1: live appH/bib unchanged (PRE pins). Script sha1: gen 2f8a262d, quote ef/682a3ed7, fem_sphere ef866a71, summary e75d7c24, moments afeea673; payload 698686f8; spliced 39470856. Returned to orchestrator.
- 2026-12-22 r2 start: addressing F1-F4 via snippets A-D.
- r2: payload_src_r2 built (make_src_r2.py), gen r2 PASS INS 9f35d138 8271B CRLF93, POST 4da99e2b 1478911B, CERT PASS 611pp. Next quote-check r2, proposal-r2.md.
- r2: quote-check r2 ALL OK (43); proposal-r2.md built by build_proposal_r2.py. Done pending return.
