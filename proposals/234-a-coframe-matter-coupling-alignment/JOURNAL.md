# JOURNAL - item 234, A.coframe-matter-coupling-alignment, round 1

## Dispatch record (2026-12-18)

- Task: NEW item 234, round 1, folder proposals/234-a-coframe-matter-coupling-alignment/.
  Target: frontier edge A.coframe-matter-coupling-alignment (R1; gap A, chain-4 head,
  rank 1, untried). Attack the upstream gate of Problem A's route-(i) coframe
  identification (appH L5152-5155) by SUPPLYING the missing data: specify a
  matrix-motivated matter coupling filling the eq:Smatrix / S_matter placeholder
  (ch03 L166-170), then derive from the coupled field equations whether
  <Phi^A_mu> aligns with the Theta-built coframe e(Theta/l^2), OR whether the
  coupling deforms the eq:V vacuum manifold so the e^T e = I obstruction is evaded
  in a derived way.
- Disposition rule from the dispatch: POSITIVE -> alignment lemma, possible payload
  with anchors; NEGATIVE -> precise bounded result with exact hypothesis class +
  non-extension list + relaxations a within-core route could pursue. RECORD-ONLY
  expected for a bounded negative (item-231/233 precedent).
- Hard constraints honored: no fundamental metric/coframe input (emergence kept);
  no closure by scope (Problem A stays OPEN / CRITICAL PATH / PROGRAMME
  CONDITIONAL; any positive stays PROGRAMME-CONDITIONAL per ch17 L671-676); do not
  re-propose item 233's bounded negative or item 231's C_B class; no invented
  citations or numbers.

## Sources read (digest + targeted reads)

- chapters/ch03-matrix-action.tex L96-205 (def:matrix-coords, eq:NC, eq:Smatrix,
  S_matter placeholder L166-170, def:matrix-coords-ext), L203-297 (eq:Smicro,
  eq:V, eq:vacuum-manifold, eq:VEV, ass:frame-lock), L300-369 (eq:Phi-eom,
  ass:dictionary incl. the item-127 kinetic-sign no-go at L362).
- chapters/appH-microscopic-proofs.tex L5098-5172 (Poisson-limit paragraph:
  scalar sector O_s with K, the Frame paragraph L5143-5155, connection sector),
  L5240-5294 (the "what four matrix coordinates can supply" paragraph; the
  displayed iff at L5272; closing scope L5274), L2190-2197 (Problem A Missing
  step), and the Problem A ledger label context.
- chapters/ch04-vierbein-emergence.tex L75-150 (Repair II, eq:vev-is-frame,
  "after the internal and tangent bases have been identified"; the two repairs do
  not agree).
- chapters/ch17-agenda.tex L660-689 (A-gate L671-676; alternate scope).
- reports/graph/frontier.yaml: the edge A.coframe-matter-coupling-alignment
  (named_as, requires_symbols, available_from, missing_inputs, prior_attempts,
  lead_for_researcher, closable_now, rank_reason) read in full via targeted grep
  (file 3.2 MB, never read whole).
- reports/ledger.md ## 233 (L7602-7681) in full (claim, rounds/verdict, package,
  NOT-claimed list, milestone, routing R1-R4, disposition RECORD-ONLY).
- proposals/233-a-coframe-identification-route-i/proposal-r2.md Sec 4.4 (non-
  derivability inventory), 4.5 (bounded negative + hypothesis class), 4.6 (inputs
  (a)-(d); C7 sharpening), 4.7 (ranked routes R1-R4), 4.8.
- Pins confirmed at dispatch: appH byte-unchanged (969868f3..., 1,353,883 B,
  6778 lines); digest compact, DIGEST CURRENT per dispatch statement (not
  re-run; navigation only).

## Plan

1. Originating mathematics (mine, within the NAMCG core):
   a. Coupling inventory: enumerate the matrix-motivated couplings the manuscript
      itself contemplates (Weyl-map/star-product M1; adjoint commutator transfer
      M2, forced by the displayed item-127 no-go to K-built kinetic; Yukawa-type
      lock M3 (ch03 L259-260 grammar); cubic C-term M4 (pure X); fermionic
      determinant and Moyal corrections as out-of-class items).
   b. Scaling lemma (new): for the forced leading-order system (K-kinetic or
      g^(0)-kinetic + eq:V), the alignment ansatz Phi = v e(Theta) is NOT a
      universal solution of the coupled field equations: the residual R(Theta)
      is a Laurent polynomial in the scaling parameter s (Theta -> s Theta) and
      in the scale tie l (l -> s l), with a top-weight coefficient
      proportional to rho e e^T e (resp. l^6 e0 e0^T e0), which cannot vanish
      for invertible e. Hence alignment holds only on a proper subvariety of
      Theta-jet space; for constant Theta the subvariety is exactly the
      item-233 complex-structure class (e^T e = I iff omega-hat^2 = -I).
   c. Selection/energy argument: for constant generic Theta the aligned
      configuration has strictly positive potential energy (lambda v^4/4)
      Tr((e^T e - I)^2) > 0 above the vacuum-manifold minimum; it is not even a
      critical point; on the compatibility subvariety it is stationary but the
      Euclidean energy exceeds the constant vacuum's zero energy; Theta is
      background data (ch03 L112-114), so nothing selects the aligned member.
   d. Grammar result: no displayed invariant contracts Theta's coordinate
      indices with Phi's internal indices; the only bridge is the assumed
      frame-lock (eq:vev-is-frame "after the internal and tangent bases have
      been identified") = missing input (d) / route R3. Hence the deformed-
      vacuum branch has no matrix-motivated mechanism at leading order; any
      explicit bridge is a hand-chosen coupling (phenomenological input, not
      derivation-grade).
   e. Vanishing dressings (checks): Tr(Phi^dagger [X_mu, X^mu] Phi) vanishes
      identically (Theta_mu^mu = 0 by antisymmetry, exact at the matrix level);
      the double-commutator dressing is a second-order differential operator
      whose ansatz residual has a different scaling weight (no cancellation).
2. Verification scripts (proposals/234-.../verify234_r1.py + saved output):
   - A: independent re-verification of the displayed iff algebra: E E^T + Omega^2
     = 0 exact (delta-contraction reading), random + structured Theta.
   - B: scaling-weight decomposition of R(sTheta) and R(s l): symbolic collection
     in powers of s, confirming weights {-1,-3,-5} (Theta-scaling) and
     {+2,+2,+6} (l-scaling) and the non-vanishing top coefficients.
   - C: residual evaluation at the ansatz for non-constant Theta(x) families
     (incl. the rem:ch3-varying-theta example a dyadic_1 + b(y) dyadic_2 and
     generic perturbations): R != 0, no hidden identity; constant generic Theta
     residual = potential defect only.
   - D: energy comparison E[v e] vs E[v U] (Euclidean section): positivity and
     the equality case e^T e = I and de = 0.
   - E: Theta_mu^mu = 0 check; double-commutator Poisson limit weight check.
   - Teeth: off-default parameters, counterexamples (Theta outside the complex-
     structure class; l and v and lambda varied), positive controls (the
     item-233 subclass must give residual zero for the constant case).
3. Write proposal-r1.md section by section (<= 50 lines per write), journaling
   after each section. Sections: Result; Target and status; Source reading;
   Research and reasoning (4.1-4.8 subsections); Claim classification; Proposed
   changes (RECORD-ONLY expected: no chapters/ payload; record in the ledger);
   Verification scripts + reproduction pack; Decisions Taken; Milestone
   assessment; Status-label recommendation; Author decision needed; Remaining
   open step; Special instructions for the gatekeeper.
4. Disposition expectation: RECORD-ONLY bounded negative with the exact class
   and the ranked fork menu (R2 with the strengthened caveat, R3/D1, out-of-class
   computations). No label changes. Problem A stays OPEN.

## Log

- [t0] Folder created. JOURNAL started. Sources read as above. Next: write
  verify234_r1.py.
- [t1] verify234_r1.py written (chunks: helpers; check A iff re-verification;
  check F convention pinning; check B1 scaling lemma in jet symbols with
  Theta->sTheta and l->s l weight decompositions; check C residual on
  constant-generic / Jacobi-unimodular-nonconstant / generic-perturbation
  families with exact rational point evaluations and the subclass positive
  control; check D Euclidean energy comparison incl. the conjugated-complex-
  structure non-constant pointwise-subclass family (selection fails even
  pointwise) and the constant-subclass equality control; check E vanishing
  Casimir dressing Tr(eta Theta)=0, double-commutator symbol = -K, the
  C2-family proportionality T + rho L E = 0 (conditional on rho^2 K^22
  constant along the varying direction, verified 1/a^2), its failure on a
  generic family, and the E2d normality obstruction [E, E E^T] != 0,
  E E^T not proportional to E^T E).
- [t2] KEY FINDING during writing (honest refinement): the double-commutator
  dressing [X_mu,[X^mu,Phi]] has principal symbol -K (the SAME two-Theta
  eta-contraction as the forced K-kinetic tensor), and on the C2 family the
  residuals are exactly proportional (T = -rho L E, because rho^2 K^{22} =
  1/a^2 is constant along x). This does NOT reopen the positive branch: the
  eq:V algebraic defect (weights -3,-5 under Theta-scaling; +2,+6 under
  l-scaling) is jet-free, jet-degree separation forces any derivative-coupling
  coefficient to zero on those classes, and the remaining algebraic
  cancellation requires E E^T = -kappa E^T E which the PSD/similarity argument
  reduces to kappa = -1 and [E, E E^T] = 0 (normality), false for generic
  Theta (check E2d). Recorded as a check, not a theorem-level claim beyond
  the sampled families.
- [t3] First run of verify234_r1.py launched in background (job bu2a5ar2b,
  output to verify234_r1_output.txt); the B1 jet-symbol simplification is the
  slow part. Will inspect on completion; if too slow, optimize B1 (per-entry
  cancel, or reduced-symbol symbolic + full-entry exact-rational numeric).
- [t4] Starting proposal-r1.md section by section.
- [t5] proposal-r1.md started: header + Result section written (bounded
  negative headline; four findings; RECORD-ONLY disposition). Next: Target
  and status.
- [t6] appH L15-20 re-read live: Problem A label confirmed OPEN / CRITICAL
  PATH (matrix-derived) / PROGRAMME CONDITIONAL. Target and status section
  written (edge record quoted from frontier.yaml; Missing step appH
  L2190-2197 untouched/blocked; consumer + ch17 gate; discrepancy flag
  none). Next: Source reading.
- [t7] Source reading section written (digest + targeted reads; full list of
  in-full passages; pins; not-read list; no mandatory full scan). Next:
  Research and reasoning 4.1 (coupling inventory).
- [t8] Research 4.0 (setting/notation, ansatz (A), forced readings,
  convention pinning via check F) and 4.1 (coupling inventory M1-M4 +
  vanishing/differential dressings + out-of-class list) written. Next: 4.2
  scaling lemma.
- [t9] Research 4.2 (scaling lemma: statement, proof sketch, consequence,
  verification pointer to check B1) written. Next: 4.3 selection/energy.
- [t10] Research 4.3 (selection/energy obstruction: Delta >= 0, equality
  iff constant subclass, conjugated-family gradient cost, background
  Theta = no selection, positive-codimension locus; scope of the no-claim)
  written. Next: 4.4 deformed-vacuum branch (grammar lemma + normality
  obstruction).
- [t11] Research 4.4 (deformed-vacuum branch: grammar lemma - no
  coordinate x internal invariant bridge; only bridge = assumed frame-lock
  = item-233 input (d)/route R3; normality obstruction EE^T = -kappa E^TE
  => [E,EE^T]=0, fails generic (check E2d); jet-degree separation forces
  derivative coefficients to zero on the jet-free defect) written. Next:
  4.5 double-commutator refinement (E2b/E2c).
- [t12] Patched 4.3 (C2 variable = coordinate x^2 clarification, matches
  script Symbol("x2")). Wrote 4.5 (double-commutator refinement: E1
  vanishing, E2a symbol -K, E2b proportionality on C2 via rho^2 K^22 = 1/a^2
  constant, E2c no identity, jet-degree separation closes the branch) and
  4.6 (relation to item 233: quotable record vs new content list). Next:
  4.7 ranked fork menu, 4.8 comparison with original target.
- [t13] Wrote 4.7 (ranked fork menu F1-F4: F1 = R3/D1 derived frame-lock
  first, gated; F2 = R2 sharpened, not standalone; F3 = out-of-class leads
  with item-234 acceptance constraints; F4 = R4 record-only bottom;
  upstream gating note transfers grammar lemma) and 4.8 (comparison with
  original target; gap narrowed to frame-lock bridge; RECORD-ONLY). Next:
  Claim classification section.
- [t14] Wrote Claim classification (10 established items with check
  pointers; conditional hypothesis class; inputs; conjecture routing F3;
  unresolved). Note: items 5 and 10 depend on check B1/E2 run completion -
  background job bu2a5ar2b still running (output file 0 bytes as of t14;
  buffered stdout). Next: Proposed changes section.
- [t15] Wrote Proposed changes (RECORD-ONLY: no chapters/ payload, no
  stale passages, suggested ledger record block for the orchestrator,
  frontier note). Next: Verification scripts + reproduction pack.
- [t16] Wrote Verification scripts section (checks A-F inventory,
  reproduction pack: command, interpreter python 3.11.9 / sympy 1.14.0,
  expected invariant "ALL CHECKS PASS" + exit 0, positive controls as
  teeth). Run record left as a placeholder pending background job
  bu2a5ar2b (still running at 00:52, started 00:40, PID 8820 alive).
  Next: Decisions Taken, Milestone assessment, Status-label recommendation,
  Author decision needed, Remaining open step, Special instructions.
- [t17] Precision patches: (a) 4.2 item 2 rescoped for l(x) (defect
  vanishing locus l-independent pointwise; constant-l weight mismatch
  verified B2; no overclaim for smooth l(x) beyond the pointwise argument);
  (b) claim item 5 aligned; (c) ledger block l-tie line aligned; (d) 4.2
  lemma restated in the rho-multiplied numerator form + reading-invariance
  paragraph (O_s form weight +1, g-density form weight -3, cubic defect
  weight -5 nonzero in every reading); (e) claim item 5 form note. Wrote
  verify234_r1_addendum.py (8 identities, all True, ADDENDUM PASS, exit 0,
  recorded) and patched the Verification scripts section with its
  reproduction pack. Verified G = l^4 K^-1, det G = -l^16/Pf^4, sqrt|g|
  g^mn = l^4 rho^2 K^mn and all weights on a random rational Theta, l=3/2.
  Next: Decisions Taken + Milestone assessment.
- [t18] Wrote Decisions Taken (7 decisions: inventory-not-invention;
  C2 family choice; E2 honest refinement; l(x) scoping; RECORD-ONLY;
  F1-first ranking despite gate; addendum script separation) and Milestone
  assessment (routine, trigger 2 arguable in bounded form - gatekeeper
  decides; triggers 1/3/4/5 do not fire). Next: Status-label recommendation,
  Author decision needed, Remaining open step, Special instructions.
- [t19] Wrote Status-label recommendation (none; critical-path set
  re-derived A,B,C,D1,E,F,G-derived,N; A label live-read unchanged),
  Author decision needed (none; D1/chain-7 park pre-existing), Remaining
  open step (F1 primary, F3 alternative, upstream modular identification
  untouched), Special instructions for the gatekeeper (scope limits,
  not-a-repeat split, re-check list incl. E2b mechanism c1 = -1/2 d2 K^22,
  run-record status, positive controls as teeth). Next: fill Run record
  when bu2a5ar2b completes; final JOURNAL entry; return summary.
- [t20] QA pass over 4.0-4.8 + self-correction: replaced the 4.4 normality
  obstruction (proportionality sketch EE^T = -kappa E^TE not supportable as
  written) with the spectrum obstruction: eigenvalues of EE^T = -Omega^2 are
  l^4/lambda_j^2 doubly degenerate (Theta real antisym: +-i lambda_j;
  J^2=-I), V(vE) = 2U(m1)+2U(m2), m_j = v^2 l^4/lambda_j^2; algebraic
  criticality forces f(m1)+f(m2)=0, f = m U'(m); arbitrary background Theta
  => (m1,m2) spans (0,inf)^2 => U constant; fixed Theta => eigenvalue curve
  selection (dynamical-Theta, out of class). eq:V minimum re-derived as
  lambda_j^2 = l^4. Patched: Result finding 4, claim item 7, ledger block,
  gatekeeper re-check list, F3 constraints (4.7 + Remaining open step),
  4.6 new-content list, 4.8, 4.4 heading, Decision 8 (supersession
  recorded). Also patched earlier: 4.0 two-readings weight sentence
  (rho K scale-invariant; g-density scales s^-2; conclusion reading-invariant
  via cubic defect), Result finding 2 l(x) scoping, blank line before
  ## Target and status, appH L14-19 ledger-label refs, ch04 L75-159, Pf=16
  is the l=2 evaluation (Pf Theta = l^4 Pf(Jhat) general), "Sec. 7" ->
  Verification scripts section. Main script run still in background
  (PID 8820, mem growing 265->351 MB over 20 min; B1 is the bottleneck).
  Next: fill Run record when bu2a5ar2b completes; final JOURNAL entry;
  return summary.
- [t21] Re-derived the (N') trace condition from scratch to make the 4.4
  derivation gatekeeper-proof: d(Tr U(Phi^dag Phi)) = 2v Tr(E^T U'(M)
  dPhi) at Phi = vE (M = v^2 EE^T, U' symmetric), so stationarity is
  E^T U'(M) = 0; right-multiply by E, trace: Tr(U'(M) EE^T) = 0; with
  eigenvalues m_j = v^2 l^4/lambda_j^2 doubly degenerate:
  2[m_1 U'(m_1) + m_2 U'(m_2)] = 0 <=> f(m_1)+f(m_2) = 0, f = m U'.
  Verified the eq:V re-derivation (min at m_j = v^2 <=> lambda_j^2 = l^4
  <=> (Theta/l^2)^2 = -I) and the arbitrariness step (lambda_1, lambda_2
  > 0 arbitrary via normal form lambda_1 J (+) lambda_2 J; m_j spans
  (0,inf)^2; m_1 = m_2 forces f == 0). Patched the 4.4 text to state the
  exact stationarity equation and trace step. Next: Run record when
  bu2a5ar2b completes; final JOURNAL entry; return summary.
- [t22] Precision fix on the l(x) statements (Result finding 2 + 4.2
  item 2): the defect vanishes pointwise only where (Theta/l^2)^2 = -I,
  i.e. lambda_1(x)^2 = lambda_2(x)^2 = l(x)^4; for generic background
  Theta (lambda_1 != lambda_2 on an open set) no l(x) != 0 (pointwise or
  smooth) makes the defect vanish. Removed the misleading "vanishing locus
  is l-independent" phrasing (the locus in Theta-space DOES move with l;
  what fails is the joint condition for generic Theta). Also confirmed the
  (N') derivation chain once more: stationarity E^T U'(M) = 0 (variation
  of Tr U(Phi^dag Phi), U' symmetric), trace gives f(m_1)+f(m_2) = 0.
  Next: write fast B1 backup script (exact rational sampling + weight
  fits, importing build_jets from the main script) while bu2a5ar2b runs.
- [t23] Script-run management (deadline pressure from B1's 90-symbol
  simplify): (a) wrote verify234_r1_b1fast.py (sympy-based fast fit
  importing build_jets) - it exceeded 280s without completing, was
  terminated and DELETED as superseded; (b) wrote verify234_r1_b1frac.py -
  pure fractions.Fraction, standalone, transcribes build_jets definition
  for definition, with transcription guards G1-G3 (EE^T+Omega^2=0, K
  symmetric, Pf^2=det), structural controls (subclass R(1)=0; A=0, B=-C
  all entries; l-control A2+C6=0 all entries), Theta-weight fits
  {-1,-3,-5} (fit s=1,2,3; exact consistency at s=1/2,5) and l-weight fits
  {+2,+6} (fit s=1,2; consistency s=3,1/2,5) on generic seeds, teeth C5!=0,
  C6!=0. First run: 1 FAIL - control block used t6 rebound by the generic
  loop (script bug, check had teeth); fixed with dedicated t6c; final run
  29 ok / B1FRAC PASS / exit 0 in 1.6s, output saved
  verify234_r1_b1frac_output.txt. (c) Optimized check_B1 in
  verify234_r1.py: per-entry sp.cancel instead of sp.simplify on the
  90-symbol matrices; teeth via small det(E) = -l^8/Pf^2 and closed form
  det(rho EEE^T) = rho^4 det(E)^3 = -l^24/Pf^10 (three E factors, not two);
  dropped the Poly power scan (identity establishes support; b1frac
  verifies it numerically). Original bytes preserved:
  verify234_r1_r1orig.py.bak, sha1 a6aae1b0f13c4cae2d0259c42f2729c861024a4f
  (both pre-edit file and bak). Old simplify-based run (PID 8820, 40+ min,
  0 bytes buffered output) TERMINATED as superseded; its empty output file
  verify234_r1_output.txt remains as a record of the abandoned run. New
  run launched unbuffered: background job birssp312 ->
  verify234_r1_output_v2.txt. Next: update Verification scripts section
  (b1frac + v2 run record); final QA of tail sections; final JOURNAL;
  return summary.

## t24 (2026-12-18): gatekeeper-bullet fixes (post-QA)

- Patched 'Special instructions for the gatekeeper': re-check bullet now cites check B1 + B1l + b1frac; Run record bullet updated to current facts (bu2a5ar2b terminated/superseded, empty output kept; check_B1 re-tacticed to per-entry cancel with original bytes in verify234_r1_r1orig.py.bak sha1 a6aae1b0f13c4cae2d0259c42f2729c861024a4f; optimized run = job birssp312 -> verify234_r1_output_v2.txt in progress at submission; addendum + b1frac fast).
- Verified: no other stale references to bu2a5ar2b outside the Run record subsection (grep).

## t25 (2026-12-18): check-F FAIL diagnosis (check-code bug), fix, v2 termination, v3 launch

- v2 run (job birssp312, PID 10460, script sha1 6989f666a9ec80166c418cbf5fb34472646702db) reached check F at 01:17 and printed 2 F FAILs (gram vs K^-1/eta K^-1 eta; subclass reflection vs K^-1).
- Diagnosis: BOTH were convention bugs in check_F code - missing l^4 factors. Correct identities (re-derived by hand + confirmed on random rational Theta at l=2,3/2 and on the subclass, standalone sympy, all True):
  G := E eta E^T = l^4 K^{-1};  E^T eta E = l^4 eta K^{-1} eta = eta G eta;  (E eta) antisymmetric (displayed coframe condition, appH L5147);
  subclass Theta = l^2 J, J^2 = -I:  G = l^4 K^{-1} = I - 2 n n^T, n = -omeegahat e_0 (spatial unit), G n = -n.
- Provenance of reflection form: item 008 (proposals/008-auto-target/check_embedding_and_vacuum.py): G_008 = e^T eta e with e = eta^{-1} omega_hat; e_008^T eta e_008 = omega_hat^T eta omega_hat = E eta E^T = G (same object). An earlier hand computation of J0 eta J0 as diag(-1,1,-1,1) was wrong (row-3 index slip); correct value diag(-1,1,-1,-1) matches item 008's docstring G = diag(1,-1,1,1) and the script output.
- Preservation: pre-fix bytes copied to verify234_r1_prefF.py.bak (sha1 6989f666a9ec80166c418cbf5fb34472646702db); r1orig.bak untouched (a6aae1b0f13c4cae2d0259c42f2729c861024a4f).
- Fix applied to verify234_r1.py (docstring F + check_F rewritten: primary identities at l=2,3/2; coframe antisymmetry; reflection with l^4 + Gn=-n; no scalar-matrix subtraction). Final script sha1 6194449d9a39be8f20cde59afbf96ce899faad68; parse OK.
- Standalone test of fixed check_F: 11/11 PASS, FAILURES: [] (G diag(1,-1,1,1) = I-2nn^T, n=(0,-1,0,0) on the subclass).
- v2 terminated via taskkill PID 10460 at 01:28 (before B1 completed; its output verify234_r1_output_v2.txt kept as the bug record). v3 launched: job brd4j4s4j, python -u verify234_r1.py > verify234_r1_output_v3.txt.
- Proposal patched (6 places): claim-5 run note; F description (correct identities + first-version-bug note); saved-output list (v3 primary, v2/v1 kept as records); Run record subsection (3 runs, hashes, diagnosis, provenance, JOURNAL t26 pointer); gatekeeper re-check bullet (F identities added); gatekeeper run-record bullet (v3 = recorded run; v2 FAILs not mathematical).
- REMAINING: await v3 (brd4j4s4j) completion notification; on ALL CHECKS PASS/exit 0 append run-record status + timing (JOURNAL t26) and update claim items 5/10 'run in progress' notes; then final orchestrator summary.
- t25 addendum: created verify234_r1_checkF_only.py (standalone runner for the fixed check_F) + saved output verify234_r1_checkF_only_output.txt (11 [PASS], FAILURES: [], exit 0, 2026-12-18); proposal 'Verification scripts' section now lists it before the Run record.

## t26 (2026-12-18): v3 completion, check-D FAIL diagnosis (second check-code bug), fix, v4 launch

- v3 (job brd4j4s4j, script sha1 6194449d9a39be8f20cde59afbf96ce899faad68) ran to completion 01:28-03:08 (~100 min, B1 dominating): 55 [PASS], 1 [FAIL], v3 exit=1. FAIL: 'D: K_E = Theta^T Theta positive definite on random Theta -- multiplicities [2, 2]'.
- Diagnosis: check-code bug, not mathematics. First-version D demanded all eigenvalue multiplicities == 1 (distinct eigenvalues); that is unsatisfiable for EVERY real antisymmetric 4x4 Theta: spectrum +-i lambda_1, +-i lambda_2 => K_E = -Theta^2 has eigenvalues lambda_1^2, lambda_1^2, lambda_2^2, lambda_2^2, always doubly degenerate. The test Theta (entries [1,2,3,1/2,1/3,1/4]) has Pf = 13/12 != 0, so K_E IS positive definite: Sylvester minors [14, 271/18, 1183/192, 28561/20736] all > 0; K_E^{22} = 69/16 > 0. (Parallel: the proposal's spectrum obstruction 4.4 already uses the double degeneracy of EE^T = -Omega^2 correctly; check D had inverted the same structural fact.)
- Fix: check_D sub-check replaced by (i) exact Sylvester positivity, (ii) even-multiplicity structural pin, (iii) K_E^{22} > 0, (iv) teeth: degenerate Theta entries [1,1,1,0,1,1] (Pf = 0) -> det K_E = 0, rank K_E = 2. Pre-fix bytes: verify234_r1_preD.py.bak (sha1 6194449d9a39be8f20cde59afbf96ce899faad68 = v3 run bytes). Final script sha1 ef627cb8267c1b54b25206f17dea6938dc0bdf3d; parse OK.
- Standalone: created verify234_r1_checkD_only.py; recorded run -> 12 [PASS], FAILURES: [], exit 0; output saved verify234_r1_checkD_only_output.txt (2026-12-18).
- v4 launched: job bxolgn4bs, python -u verify234_r1.py > verify234_r1_output_v4.txt (final bytes). Expect ~100 min.
- sha1 chain: r1orig.bak a6aae1b0f13c4cae2d0259c42f2729c861024a4f (v1, terminated, empty output); prefF.bak 6989f666a9ec80166c418cbf5fb34472646702db (v2, terminated after 2 F FAILs); preD.bak 6194449d9a39be8f20cde59afbf96ce899faad68 (v3, 55 PASS + 1 D FAIL); final ef627cb8267c1b54b25206f17dea6938dc0bdf3d (v4).
- Proposal patched (7 places): check-D description (Sylvester + degeneracy fact + teeth + first-version-bug note); saved-output list (v4 primary; v3/v2/v1 kept as records); run-time note (~100 min observed); 'Four runs'; check-D runner paragraph; Run record tail (runs (3)-(4) with full diagnosis and sha1 chain); gatekeeper run-record bullet; gatekeeper re-check bullet (K_E double-degeneracy fact added).
- REMAINING: await v4 (bxolgn4bs) notification; expect 'ALL CHECKS PASS' + exit 0; then append run-record completion status + timing (JOURNAL t27), update claim items 5/10 and gatekeeper bullet 'in progress at submission' notes, and return the final <=15-line orchestrator summary.

## t27 (2026-12-18): v4 completion - item 234 r1 FINAL

- v4 (job bxolgn4bs; final bytes sha1 ef627cb8267c1b54b25206f17dea6938dc0bdf3d) completed 04:51 (~100 min, B1 dominating): 'ALL CHECKS PASS', 59 [PASS] lines, zero FAIL, v4 exit=0. Saved: verify234_r1_output_v4.txt.
- Proposal patched (5 places): Run record run-(4) completion status; saved-output bullet (ALL CHECKS PASS, 59, exit 0); claim-5 note (check B1 PASS in recorded run v4); claim-10 note (E2b/E2c PASS in v4); gatekeeper run-record bullet (v4 completed). First e5 attempt failed its anchor assert (line begins '  D). The recorded run is (4):' mid-line) - script asserted before writing, so no partial application; re-applied with corrected anchor. grep 'in progress' now empty.
- Verification stack FINAL: main v4 ALL CHECKS PASS (59 checks); addendum PASS (8 identities); b1frac PASS (29 checks, 1.6 s); checkF_only 11/11 PASS; checkD_only 12/12 PASS. .bak sha1 chain: a6aae1b0 (r1orig/v1) -> 6989f666 (prefF/v2) -> 6194449d (preD/v3) -> ef627cb8 (final/v4).
- REMAINING: none researcher-side. proposal-r1.md is final. Next: orchestrator routes to gatekeeper. Disposition RECORD-ONLY (ledger record block + frontier note in 'Proposed changes'); Problem A unchanged: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; milestone assessment routine (trigger 2 arguable in bounded form; gatekeeper decides).
