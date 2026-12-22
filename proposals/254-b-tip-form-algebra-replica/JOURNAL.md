# Item 254 journal (researcher, round 1)

## Checkpoint 1 - source reading done
- appH live sha1 7aaf68cbafba727cf8f28688b60cfb18a9e159e7 (= PRE pin); DIGEST CURRENT (dirty-tree caveat).
- Read in full: appH L2196-2520 (B entry, 252 para L2372-2447, 253 para L2448-2518), replica insertion identity
  (L2925-2965), SD insertion + Jacobians (L3225-3258), algebra replica (L3259-3277), Dirac on algebra replica
  (L3278-3300), Renyi trace constant-Theta + selected coordinate matrix w (L3301-3327), nonconstant-Theta modular
  flow (L3328-3356), delta-rho=0 directions (L3357-3378); ch17 L650-712; ch03 eq:Smatrix; ch06 ass:EE;
  ledger ## 252, ## 253; review-253-r3; frontier recommended_next_target_post253; scout S2, S5.
- Key fact from integrated text: the algebra replica is NOT Tr rho_D^n of the constant-Theta state (L3313-3321);
  the twisted coordinate matrix w (offsets c_r = c + r/n) realises (Tr rho_D^n)^n for scalar/ghost/a3/a4.
  => the "actual cover" with a matrix realisation is w. Plan: analyse w (main) + algebra replica (secondary).
- Route: (E1) exact lift A(w)=A(I(x)X+Delta); (E2) tree Hessian of rotation-covariant displacements (only dilation is
  a zero mode; flux generator H_S u tip-localised); (E3) double-Faulhaber lemma; (E4) heat-trace numerics on
  single-twist block: exact constant vs first-order-in-T (item-252 premise) vs first-order-in-a (item-253 u).

## Checkpoint 2 - computation done
- verify254.py: 46 PASS, 0 FAIL, 8 controls fired, rc 0, ~150 s (output sha1 7f752781...; script 959bdfee...).
- Findings: (A) A(w)=I(x)A(X)+DA[Delta]+1/2D2A exact, n^2-copy normalisation exact, partial trace formula;
  (B) u=1/2(N+1)^{-1}X, uX^+=theta I, [u,X^+]=theta|0><0|; H_S u = -2theta mu0 |0><1|; real rotation-covariant
  tree zero modes = dilation only (sympy nullity 1); imaginary = diagonal gauge; algebra-replica generator not zero mode.
  (C) transported part DA(X)[Delta_a] heat-trace response ~1/t -> 0 (no area term); first-order-in-T grows
  -(a^2/4) ln N (slope ratio 1.005/1.018 at t=5); exact difference converges in N; d2/da2 grows with t.
- Exploration notes: full-block exact large-t constant approaches -a(1-a)/2 only slowly (t^-a tails) and t=1280 at
  N=3000 is edge-contaminated -> NOT quoted; rely on integrated appH value + continuum AB result.
- Next: payload_src_r1.tex, generator via kit, cert, quote-check, proposal-r1.md.

## Checkpoint 3 - payload, generator, quote check, cert done
- payload_src_r1.tex (LF) e63c0643... -> payload_r1_crlf.tex 1260f90f... 6203 B 71 CRLF; anchor PRE L2519 (unique,
  directly after item-253 paragraph PRE L2448); POST cc895043ad61cc53ced8331f72ba375fed504190 / 1,421,807 B;
  payload POST L2519-2589, anchor -> POST L2590. Kit guards CLEAN, 22 kit CTRL + 9 extra CTRL fired.
- check_quoted_254.py: 8 quotes + bound + parameter tokens, 4 controls fired, QUOTE CHECK PASS.
- cert: rc [0,0,0,0], 0 undefined, 0 multiply, Overfull 0 (>2pt 0), 595 pp, probes 1/34, CERT PASS.
- Next: proposal-r1.md.

## Checkpoint 4 - one-loop stationarity lemma added; r1 complete
- Found in exploration: finitely supported both-sided displacements give EXACTLY zero first-order heat-trace
  response (1e-16). Proof: displacement-operator translation covariance + irreducibility + rotation phase =>
  one-loop current J = 0 at Heisenberg X. Added to payload (3 sentences) and verify (C6, C7 + edge controls).
- verify254: 49 PASS / 0 FAIL / 10 controls (sha1 out e63a21c9...). Payload 85cdb1e3... 6860 B 77 CRLF;
  POST ac54feea789265920bf6e9b4b663c8174f3dfb75 / 1,422,464 B; cert PASS (0 undefined, Overfull 0, 595 pp).
- quote check PASS (8 quotes). proposal-r1.md updated (hashes, lemma 2b, gatekeeper (d) revised, no
  unpinned exploration numbers). DONE r1.

## Round 2 - checkpoint 1 (review-r1 F1-F8)
- PRE re-verified 7aaf68cb... / 1415604 B. r1 files untouched (payload_r1 85cdb1e3, spliced-r1 ac54feea).
- verify254_r2.py: 21 PASS / 0 FAIL / 4 controls (F: (1/24)(1/n-n), +1/12 vs 1/6; T: two-sided slope
  -(c_s-c_r)^2/4 reproduced: (0.25,0.75) -0.06348 vs -0.0625; adjoint (0.6,0.6) 0.00134).
- payload_src_r2 via make_src_r2.py (S1-S8 + F8 sentence) + reflow_src_r2.py; INS ed874505 7701 B 84 CRLF;
  POST 4346586c / 1423305 B; generator guards CLEAN + wording guard; quote check r2 PASS; cert PASS (597 pp).
- Deviations: N=infty -> "infinite matrix size" (N = number operator in the paragraph); S3 "contact term" ->
  "(1/n-n) tilde P_n" (the normalisation paragraph names a contact operator). Next: proposal-r2.md.
- r2 proposal-r2.md written; control counts corrected (12 extra gen, 4 quote-check). DONE r2.
