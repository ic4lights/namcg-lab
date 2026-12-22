# JOURNAL 261-b-parametrix-remainder (round 1)
- 2026-12-22 start. PRE appH sha1 4da99e2b7bcf311439c8d0853b28e1a3f3f15f12, bib 184f5bf78fc2629cce5652ed874ceb6d59ee7423. DIGEST CURRENT.
- Read: appH L3015-3230 (items 259, 260), 260 review r1/r2, 260 proposal r2 sec 3-5 and D1.
- Key: 260 D1 rejected differentiating MV in eps (uniformity not stated). Review-260-r1 relaxation 2: MV polyhomogeneous kernel paired with smooth functions plausibly suffices (not verified).
- MV body read (ar5iv via WebFetch, chars 0-155000 summarised): Thm 1.2 / Prop 3.4: H in Psi^{2,0,E}_{e-h}, ff index {-b-1+j,0} (no logs), td {-m+j,0}, tf empty, lf=rf E={nu+1/2+l,p}; heat space parabolic, ff coords rho=sqrt t, xi=x/rho, w=(y-y~)/rho (eq 3.1); N_ff(H) = cone heat kernel x R^b heat kernel; td construction uniform up to ff. Sec 4 trace via pushforward of restriction to D_h, G_td=-m+2N0, G_ff=-1-b+N0. Sec 5: weighted trace Tr(alpha e^{-tDelta}) by same pushforward (smooth endomorphism weight). Differentiation in mu asserted not proven -> do NOT rely on parameter route.
- PLAN (route chosen): single fixed (eps=0, constant block) operator; exact first-variation formula (item 260) -> weighted relative densities R, D_ij. Lemma: on D_h, R = s^{-2} Rhat(tau, sigma=r/tau, y, chi), D = s^{-3} Dhat(...), Rhat/Dhat smooth in tau (ff no logs), rapid decay sigma->inf (relative kernel vanishes to infinite order at td: td expansion local, flat), integrable at sigma->0 (indicial |k|/n). => weighted traces = tau^{-2} Phi(tau), Phi C^infty -> pure powers, remainder O(1) (better than O(|ln s|)). Coefficients: ff coefficient a_0 = frozen model, a_1 = Duhamel correction (model inhomogeneous heat eq + Friedrichs uniqueness) -> parity -> item-260 values.
- Kinked data: weights r^k |sin chi|^k c(y) bounded in chi, and delta(chi - j pi)/r for kinked weight E: fine (chi is a fibre coordinate).
- Numerics plan: fem_weighted_261.py on 4D sphere cover (adapted from 260): weighted traces F_W, D-weighted s*G_a, central-difference dT/deps with remainder + teeth.
- verify_261_parity.py ALL PASS (P1 generic-metric dimension-one part odd under x->-x, controls fire; P2 bookkeeping; P3 kink coefficients).
- fem_weighted_261 n=2 NR24 NTH32 L32 (352 s): ALL PASS, remainders O(1) (p<0.14), teeth p>=0.54, kink coefficients on curved edge match frozen to <2%. Output fem_weighted_summary_261_n2.out.
- n=3 NR20 run in progress; then fem_deriv_261.py (smooth, kinkb) NR20.
- Payload plan: one paragraph before the interface-deformed anchor; no edit to existing text; flag 3(c) in substance (discharges item-260 premise; tier of 259/260 C_1 sentences).
- n=3 weighted FEM ALL PASS. fem_deriv_261 (central diff h=0.1, NR32 L30, ~82 s/case): same-mesh data reference rem2 O(1) for smooth and kinkb; teeth fire. Summary fem_deriv_summary_261.out.
- payload_src_r1.tex drafted (72 lines). Next: generator gen_payload_261.py, cert, quote-check, proposal-r1.md.
JOURNAL: generator rc=0, POST d640b42b36822b3ae781e6cddc87a0b2e0d53c1e 1485028 B, INS 859416906d85660bf9d4b7bdcd07b41dbdfbd1be 6117 B. Next: cert.
- cert PASS (0 undef, 0 overfull, 613 pp); check_quoted ALL OK; selftest run. Next: proposal-r1.md
- proposal-r1.md written; ledger 259/260 read in full and proposal updated. DONE round 1 pending final hash check.
