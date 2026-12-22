# Item 255 journal (researcher, round 1)

## Checkpoint 1 - source reading done (2026-12-21)
- appH live sha1 4346586cce850c3db2e9ca5bae728066a064f5ce (= PRE pin); DIGEST CURRENT (dirty-tree caveat).
- Read in full: appH L2196-2605 (B entry; 252 L2372-2447; 253 L2448-2518; 254 L2519-2602), L2987-3050
  (which first law; replica insertion identity), L3309-3481 (SD insertion, Jacobians, algebra replica, Dirac,
  Renyi trace + w, nonconstant Theta, delta-rho=0 directions, DtN paragraph, P_* paragraph), ch06 ass:EE
  (L69-80), ch03 eq:LUV-def, ch17 L650-710, ledger ## 252-254, review-254-r2, 254 proposal-r1 s3-4, verify254.py.
- Plan:
  Part I (matrix, w, exact in twist): pull-back cover w_Phi: w w^+ = Phi(J), mu^2_{np+r} = Phi(p + r/n).
    Response of each twisted block to delta Phi, first order in eps (deformation) but exact in the twist
    (exact eigenvectors of the twisted chains; Duhamel). Per-column relative response -> no constant at
    large t, K-convergent (no ln K). Exact: scale deformation delta H = t d_t H. Teeth: far-field power change.
  Part II (Poisson limit, exact): first-order G-area density on Sigma = -(2/theta2) delta omega_34|Sigma,
    pull-back of d varpi -> Stokes -> delta A_G(Sigma) = 0 for compactly supported varpi; with the integrated
    DtN formula delta S_D|LUV^2 = eta delta A_G(Sigma) on rotation-invariant delta-rho=0 directions ->
    delta S_D|LUV^2 = 0 on compactly supported ones. Kinematic; does not select fixed volume (int delta rho = 0
    automatic too). Constant relative rescaling = boundary flux term.

## Checkpoint 2 - exploration (scratchpad e255/)
- explore1 (eigvec Duhamel, M=1500 vs 3000 identical => no K dependence): n=1 block response to finitely supported
  (gA) and exponentially decaying (gB=(x+1)e^{-x/8}) pull-back deformations is EXACTLY 0 at all t (the 254
  one-loop stationarity lemma); twisted blocks decay slowly.
- lowmodes.py: forward-recurrence low-mode method (eigvals<=Lam + recurrence eigvecs) reproduces the Laguerre
  closed form -t v/(1+t)^(1+alpha) for a tip potential to <2e-9 at M=40000 => mechanism: large-t constant of a
  first-order response = -rho_V(0+), rho_V = V-weighted spectral density; ~lambda^|L| for twisted sectors.
- explore2 (M=60000, t up to 3e4): twisted-sector responses decay with log-log slopes -> -|L| (0.506 for a=1/2,
  0.342 for |L|=1/3), untwisted (2,1,1) -> -1.0. No constant.
- Decided structure: (1) matrix w twist-factor inert under pull-back (exact for scale; Krein threshold mechanism
  + numerics for summable g; numerics for common shift; teeth: tip potential on untwisted l=0 -> -1, one-sided
  offset change -> -/+1/2); (2) delta-rho=0 within w class = constant relative rescaling, area term only;
  (3) Poisson limit: delta A_G(Sigma) = -(2/theta2) * flux of delta omega through Sigma = 0 for compactly
  supported delta omega (H^2_c(R^4)=0, Stokes) => with the integrated DtN formula delta S_D|LUV^2 = 0 on
  rotation-invariant delta-rho=0 directions of zero net flux; kinematic, does not use delta rho=0.

## Checkpoint 3 - verify255.py parts A/B1/B2/E PASS (C rerunning after threshold fix)
- A: 17 PASS / 0 FAIL / 1 CTRL (Laguerre exact; block (0,s) l=0 = Laguerre(a) - a/2 tip; t^a R -> -4).
- B1: 20 PASS (gB, n=2,3,4 all twisted blocks, l=0,-1, decade ratio = 10^-|L| within 25%).
- B2: 27 PASS / 12 CTRL (gA,gC,gD n=3; diagonal blocks decay t^-2 (V1=0, V symmetric => O(lam^2));
  common shift decays; right-only shift teeth fire).
- E: 11 PASS / 3 CTRL (area density -2 dw34/theta2 for generic dw; dPf; explicit Gaussian delta-rho=0 example
  with flux 0; generic Schwartz varpi flux 0; int delta rho = 0; teeth: c pi R^2, 2 pi).
- C first run: C1/C2 thresholds too tight at t=320 (truncation edge ~1e-7); fixed to 1e-9 (t<=80) / 1e-6 (t=320).
- payload_src_r1.tex drafted.

## Checkpoint 4 - payload + generator + cert
- payload_src_r1.tex final (diag-block sentence qualified: O(lambda^2) wherever tip spectral density bounded).
- gen_payload_255.py: kit guards CLEAN, 22 kit CTRL + 16 extra CTRL fired (38 FIRED lines);
  INS 53e0c9b9c0777a5453bbff3f016177ca853bad56 / 8799 B / 96 CRLF; POST 1665c867f838f5074dd79fc10fc691703b892fba
  / 1,432,104 B; anchor PRE L2603 -> POST L2699; payload POST L2603-2698.
- cert of the earlier draft (c9397385...) PASS (599 pp, 0 undef, Overfull 0); rerunning on final POST.
- Pending: part C output completion; check_quoted_255.py; proposal-r1.md.

## Checkpoint 5 - round 1 complete
- verify255: A 17/0/1, B1 20/0/0, B2 27/0/12, C 12/0/3, E 11/0/3 (PASS/FAIL/CTRL); all ALL-PASSED lines.
- gen: INS 53e0c9b9 8799 B 96 CRLF; POST 1665c867 / 1,432,104 B (independent slice recompute equal).
- check_quoted_255: 24 claims, 7 numeric tokens, 4 controls fired, PASS.
- cert: rc [0,0,0,0], 0 undefined, 0 multiply, Overfull 0 (max 0.000pt), 599 pp, probes 17/1, CERT PASS.
- proposal-r1.md written. DONE r1.

## Round 2 (wording; review-r1 F1-F5)
- payload_src_r2.tex via make_src_r2.py (6 edits + 3 rewraps); D6: F1 exact all-n clause narrowed to beta=0.
- gen r2: guards CLEAN, review-wording 15+10 controls fired; INS 5f8280b2 9292 B 102 CRLF; POST 88069758 1,432,597 B (independent slice equal).
- quote-check r2: 28 claims, 7 tokens, 4 controls, PASS. cert r2: rc 0x4, 0 undefined, Overfull 0, probes 17/1, CERT PASS.
- proposal-r2.md written. DONE r2.
