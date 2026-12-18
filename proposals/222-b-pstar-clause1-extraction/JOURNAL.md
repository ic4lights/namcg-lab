# JOURNAL - 222-b-pstar-clause1-extraction, round 1 (K=1)

Operational log for grounded resume. Date 2026-12-15, branch local/gpu.
No git write commands; nothing outside proposals/222-b-pstar-clause1-extraction/ changed.

## Pins (verified this session by direct hash)
- PRE chapters/appH-microscopic-proofs.tex sha1 db1ba18b8031ce8622c251a033d3270af173cd8c, 1340474 B (POST-221 state; matches dispatch brief).
- python 3.11.9, sympy 1.14.0.

## State: IN PROGRESS
## Milestone: symbolic-theta forcing structure FOUND (positive result)
- explore_clause1.py: 64 coupling residuals, 80 (x1,x2)-monomial coefficients, 17 jet atoms at symbolic theta.
- STRICT proportional coefficients (c = lambda*R, lambda theta-only) for ALL FOUR reduced conditions:
  d3A: resid (3,0,1) mono (0,0) lambda=+4 t1^2 t2;  resid (3,1,0) mono (0,0) lambda=-4 t1^2 t2.
  d4A: resid (2,0,1) mono (0,0) lambda=-4 t1^2 t2;  resid (2,1,0) mono (0,0) lambda=+4 t1^2 t2.
  C3:  resids (0,0,3),(0,3,0),(1,1,3),(1,3,1) mono (0,0) lambda=+-2 t1^2 t2.
  C4:  resids (0,0,2),(0,2,0),(1,1,2),(1,2,1) mono (0,0) lambda=+-2 t1^2 t2.
- All lambda are +/-2 t1^2 t2 or +/-4 t1^2 t2: nonzero POLYNOMIALS in theta, vanishing only at t1=0 or t2=0,
  both excluded by invertibility of Theta-bar (det = t1^2 t2^2, appH L2691). So clause (1) forcing holds at EVERY
  theta with t1*t2 != 0, uniformly in degree (differential-polynomial identities, general-function profiles).
- Hand-verified resid (3,0,1): N3_01 = t2*d_3(Th1[0,1]) = t2*t1^2*2*d_3 A = 2 t1^2 t2 d_3 A; Th1[0,1] even under
  sigma (S=x1^2+x2^2 even in x2), so residual = N3_01 + N3_01(sigma x) = 4 t1^2 t2 d_3 A. Consistent.
- NOTE: hand search of mixed-dTheta constant coefficients found cancellation for d3A at resids (1,0,3),(0,1,3);
  the forcing instead comes from the BLOCK component Th1[0,1]=t1^2 dw12 whose d_3 derivative carries d_3 A.

- V5 FIXED (byte surgery): reduced_matrix had a doubled-monomial bug (sp.diff(m,x3)*c with c already = coef*mons[i],
  giving coef*d(mons)*mons). Rewrote to d3A = sum(coef(0,i)*d(mons[i],x3)) etc. After fix: V5 PASSES at d=2,3,4 for
  4 random theta pairs (rank([M;R])=rank(M): 15/15, 36/36, 70/70). V5 extended d=2 -> d=2,3,4 for parameter coverage.
- verify_clause1.py FINAL: ALL PASS (V1 x4, V2 x2, V3, V3-teeth, V4 x3, V5, V5-teeth). Output: verify_output_r1.txt.
  explore_output_r1.txt saved too.
- Scope settled (frontier head edge + proposal-221-r2 Remaining open step item 3 vs item 4): my theorem is the
  degree-uniform + theta-uniform EXTRACTION theorem (item 3, the head edge) on formal profiles (Method B, r^2 kept
  formal) at symbolic theta. It is NOT the smooth-class extension (item 4 / Claim 8, the formal-r^2 extraction
  subtlety) - that stays open. Payload must keep the null-space decomposition per-degree (r1 Finding 1) and state
  input (I) as hypothesis.
- NEXT: payload_src_r1.tex + splice222_r1.py + cert222_r1.py + proposal-r1.md. Anchor = Order LUV^2 paragraph
  (appH L2742, POST-221); insert immediately after the item-221 paragraph (L2732-2741). PRE pin db1ba18b/1340474.
  Status-sentence count 18 -> 19.

## State: COMPLETE (r1 package ready for gatekeeper)
- payload_src_r1.tex (b5ca22be, 2423 B) -> INS df947c25, 2435 B, CRLF=10.
- splice222_r1.py (ad2f6bc2): PRE db1ba18b/1340474 -> POST b6d69707/1342909 (+2435); anchor PRE L2742 ->
  POST L2752; payload POST L2742-2751; status 18->19; 22 kit CTRL-FIRED + 3 custom hard-constraint guards
  (per-degree bound / input-(I) / smooth-open, each with a phrase-deletion teeth); SPLICE222 OK.
- cert222_r1 (out-of-repo, C:/Users/redgi/cert222-scratch): rc=[0,0,0,0]; 0 undef cite/ref/multiply;
  Overfull >2pt = 0 (max 0.000); 573 pp; 6 probes >=1 (input-(I) probe = 2, also in item-221 L2738);
  git diff --check rc=0 + trailing-space control FIRED; scratch removed; CERT PASS.
- verify_clause1.py: ALL PASS (V1-V5, d=2,3,4). handcheck_r1.py: the two True lines. explore: STRICT forcing.
- proposal-r1.md written: Result / Target / Source reading / Research / Claim classification / Proposed
  changes / Verification scripts / Decisions / Milestone (candidate trigger 1, bounded) / Status-label rec
  (none) / Author decision (none) / Remaining open step / Gatekeeper instructions.
- hand-derivation re-derived independently (formal-r^2 constant-coefficient extraction): dal_01 = 2A +
  2x1^2 d_S A + 2x2^2 d_S A (const coeff 2A); delta-Theta_01 const coeff 2 t1^2 A; N^3_01 const coeff
  2 t1^2 t2 d_3 A; Res(3,0,1) const coeff 4 t1^2 t2 d_3 A. Confirms the V1 table entry.
