# JOURNAL - item 226, B.nonblock-h2-pstar-smooth-class-without-regularity-hypothesis, round 1

## M0 - record reading (pins)

Read this session (all pins verified live):
- frontier.yaml sha1 3b9bdc558a0292a76aed7b1fe1de75691b3c864d, 2,903,258 B - target edge record read in full
  (recommended_next_target_post225 + the minted edge block at offset ~2009027): closable_now UNCONDITIONAL "as a
  scoped derivation package"; route shape review-named (review-223-r1 item 5: classify axis-singular profiles,
  leading-singularity classification); teeth = item-223 record (A = x^3/r^2 satisfies all 64 coupling residuals
  on r^2>0 yet violates R_1; a=1 unique in the family A = u_2/S^a).
- chapters/appH-microscopic-proofs.tex sha1 d39752ea2e28b887f800e1f73129dc4c80562bcf, 1,350,461 B - read L2688-2817
  (chain-3 record: item-221 L2732-2741, item-222 L2742-2751, item-223 L2752-2762, item-224 L2763-2772, regularity
  clause L2768, teeth L2757, chain L2736), Problem-B Missing step L2225-2234, ledger label L2202-2205.
- chapters/ch17-agenda.tex L118-137 (Problem B criterion) and L665-686 (ass:dictionary gating L671-676).
- reports/ledger.md sha1 86370637c5f5a523427319fc6eac2e4554adfa04: ## 221 (L6409-6471), ## 223 (L6540-6647),
  ## 224 (L6648-6763) read in full; ## 225 noted (fork live, context only).
- proposals/223.../verify_smooth.py (residual machinery: resid_A, the four forcing identities, V4 teeth),
  proposals/221.../pstar_nullspace.py (buildA: the 81 residuals - 1 drho + 16 metric + 64 coupling; drho =
  omb[0,1]dal[2,3] + omb[2,3]dal[0,1], omb = Theta-bar^{-1}, so drho = 0 <=> t1 dal[0,1] + t2 dal[2,3] = 0),
  proposals/224.../review-r3.md avenue 3 (L70), proposals/223.../review-r1.md item 5 (L98).

## M1 - the analysis (hand derivation, to be verified by probe)

Key structural fact (to verify): the ENTIRE P_* system is linear in d-varpi (dal): drho from dal components,
dTheta = -Thb*dal*Thb, dG = dTheta^T Thb + Thb^T dTheta, N = Thb^{ac} D_a dTheta_nm. Hence:
(a) every closed profile (d varpi = 0 on the domain) is a FULL-SYSTEM solution.
(b) On the chart minus the axis (S = r^2 > 0), the rotation-invariant ansatz admits the closed NON-exact form
    varpi = p0 * dtheta = (p0/S)(x1 dx2 - x2 dx1), i.e. profile (A,C,B3,B4) = (p0/S, 0, 0, 0).
    Hand-check: dtheta = (x1 dx2 - x2 dx1)/S is closed on S>0 (d((x1dx2-x2dx1)/S) = 0 exactly).
    => (p0/S,0,0,0) solves ALL 81 residuals pointwise on S>0 for every p0, yet A = p0/S is non-constant and the
    profile lies OUTSIDE span{r} (+) G (G requires A=0 by definition; span{r} requires A constant).
    => the UNQUALIFIED smooth-class direct sum is FALSE on the no-regularity class: bounded no-go, failure class
    = the angular cohomology residue (one-dimensional: H^1 of chart-minus-axis in the ansatz).
(c) The recorded teeth A = x^3/S: d varpi != 0; all 64 coupling residuals vanish (recorded), drho = 0 (hand:
    dal[0,1] = 2 d_S(SA) = 0, dal[2,3] = 0); hand-computation of dG[0,3] suggests the (0,3) metric condition is
    VIOLATED (dG[0,3] odd in x2, condition requires even) => the teeth are NOT full-system solutions; the
    full-system failure is the cohomology class, NOT the analytic teeth. (To verify by probe.)
(d) The chain without regularity (all steps exact except the final residue-kill):
    coupling => Res(3,0,1) = 4 t1^2 t2 [R1 + S d_S R1] etc. (item-223 record) => d_S(S R1) = 0 => S R1 = f(x3,x4);
    R3 = R4 = 0 (slice evaluation, NO regularity - item-223 record);
    R3=R4=0 => d_S(delta-omega_34) = 0 (cross-derivative, item-221 record);
    delta-rho = 0 differentiated in S => d_S^2(S A) = 0 (item-221 licensing record, exact identity);
    => S A = p(x3,x4) + S q(x3,x4);
    coupling mechanism: S R1 = d_3 p + S d_3 q = f(x3,x4) S-independent => d_3 q = 0 = d_4 q => q = q0 const;
    FINAL STEP (the only place regularity was consumed): regularity gave p = 0. REPLACEMENT HYPOTHESIS
    H_SA: "S*A extends continuously to the axis with value 0" (the dtheta-coefficient of varpi vanishes on the
    axis). Under H_SA: p = 0, A = q0 const, delta-rho => delta-omega_34 = -2 t1 q0 / t2, and the decomposition
    solution = lambda r + closed-gauge (lambda = delta-omega_34) goes through verbatim (item-224 mechanism).
    H_SA is strictly weaker than regularity at S=0 as a class hypothesis (A = x3/sqrt(S) satisfies H_SA but is
    unbounded), and on the solution set it is equivalent in effect (both force A constant) but derived here.
(e) Leading-singularity classification (review-223-r1 item 5 route): on the no-regularity class the full-system
    A-channel solutions are A = p(x3,x4)/S + q0; the coupling+delta-rho system forces this shape exactly; the
    metric conditions (to be computed) are expected to force p = const (killing the teeth p = x^3 and every
    non-constant p), leaving exactly the one-dimensional angular class p0 dtheta. VERIFY by probe.

Next: build explore_axis_singular.py (E1 dtheta class all-81; E2 teeth full-81 + metric listing; E3 general
polynomial p: solution conditions; E4 H_SA chain step) and verify_direct_sum.py (verification pack with
positive controls). Then decide the payload question.
## M2 - the probe results (explore_axis_singular.py, 23 PASS / 0 FAIL, explore_run_r1.txt)

All load-bearing claims verified symbolically (exact, Method A, S := x1^2+x2^2 substituted,
symbolic theta with t1*t2 != 0):
- E1 (NO-GO WITNESS, new): the angular profile (p0/S,0,0,0) - varpi = p0 dtheta - satisfies ALL 81
  Method-A residuals identically on S>0 (0 nonzero of 81); it is closed (all 6 dal components 0);
  dtheta is closed on S>0; and it lies OUTSIDE span{r} (+) G (A = p0/S non-constant; G requires
  A = 0). => the UNQUALIFIED smooth-class direct sum is FALSE on the no-regularity class.
- E6 (structural reason): the loop integral of dtheta around the axis is 2*pi != 0 (closed, NOT
  exact); control d(sin t) integrates to 0. The failure is a genuine cohomology residue, one-dimensional.
- E2 (record sharpening): the recorded teeth (x^3/S,0,0,0) satisfy all 64 coupling residuals + drho
  (record confirmed) but VIOLATE the metric conditions: nonzero met03, met13 (+ transposes);
  dG[0,3] has odd part -t1^2 t2 x2/S != 0 (parity obstruction). The teeth are NOT full-system
  solutions - the full-system failure is the cohomology class, not the analytic teeth.
- E3/E3-d/e/f (classification): on A = p(x3,x4)/S, C=B3=B4=0, the 81-residual system (p deg <= 2)
  has nullity 1 with the null direction exactly p = const (the angular class); the teeth direction
  p = x3 is not a solution (control). For GENERAL smooth p: the four metric residuals are exactly
  met02 = +2 t1^2 t2 x2 d_4 p/S, met03 = -2 t1^2 t2 x2 d_3 p/S, met12 = -2 t1^2 t2 x1 d_4 p/S,
  met13 = +2 t1^2 t2 x1 d_3 p/S (all four identities verified); the coefficients are nonzero off the
  slices, so the metric conditions force d_3 p = d_4 p = 0 pointwise => p = const on each connected
  component. The A-channel full-system solutions with a 1/S pole are EXACTLY the angular class.
- E4 (replacement hypothesis H_SA): the chain output S*A = p + S*q0 has limit p as S->0+; H_SA
  ("S*A extends continuously to the axis with value 0") forces p = 0, A = q0 const; under H_SA the
  difference from lambda*r has all dal components zero under the solution-set constraints (a
  closed-gauge mode) and its A-component vanishes - the item-224 decomposition algebra goes through
  with the regularity step REPLACED by the H_SA limit step.
- E5 (controls): a-family a=1/2 and a=2 leave nonzero coupling residuals (recorded uniqueness of
  a=1 fires); A = p0/S + x3 (S*A -> p0 != 0, H_SA fails) is NOT a full solution (7 nonzero of 81) -
  H_SA is genuinely consumed; the rescaling r satisfies all 81 (system not vacuous).

Conclusion: outcome class = BOTH (a) replacement hypothesis with working proof (H_SA) AND a precise
bounded no-go/classification (the angular class is the complete A-channel failure residue).
The angular class is NOT in the record (grep: no "angular"/"cohomolog"/"non-exact" in the P_*
context in ledger.md or appH) - genuine new content.

Next: verify pack (verify_direct_sum.py), payload decision, proposal-r1.md.

## M3 - payload, splice, compile certificate

- payload_src_r1.tex (3,411 B source; 3,422 B CRLF-normalized): insert-only conditional paragraph,
  title carries "(conditional; not closure)", exactly one scoped status sentence verbatim
  (count 1 in payload; 21 -> 22 in POST), ASCII-only, no new \label/\cite, no trailing whitespace.
  Content: (i) the angular class (p0/S,0,0,0) = p0 dtheta solves every residual on r^2>0 yet lies
  outside span{r} (+) G => unqualified direct sum false without regularity; (ii) the metric
  classification (four exact residual identities force d_3 p = d_4 p = 0; the teeth are not
  full-system solutions); (iii) the replacement hypothesis (r^2 A extends continuously to the axis
  with value 0), strictly weaker than regularity as a class hypothesis, under which the chain runs
  with the limit step. Input (I) stated as hypothesis (Osterwalder-Schrader reconstruction); no
  resolution of the 225 fork; no label change; no closure claim.
- splice226_r1.py: PRE pin d39752ea2e28b887f800e1f73129dc4c80562bcf / 1,350,461 B verified; anchor
  = the unique Order-LUV^2 paragraph line containing b'locality of the coupling on the replica cover'
  (L2773, preceded by a CRLF blank line); insert-only (NO coherence fixes: the item-223 teeth clause
  L2757 and the item-224 conditional L2768 stay TRUE under the new result). Guards: pk.check_payload
  CLEAN + 23 kit positive controls FIRED + manual teeth for token pins 2..3 (chart minus the axis: 2,
  regularity hypothesis: 2) + three overclaim extra_forbidden controls FIRED
  (overclaim-holds-without / overclaim-arbitrary-profiles / overclaim-unconditional) +
  escape_survival(source, payload) == {} (fixed: the first draft compared payload to itself - vacuous;
  corrected before the run). POST sha1 969868f3808857c3351b1ffa0e6d761311bc0b44, 1,353,883 B =
  PRE 1,350,461 + INS 3,422 exactly; status count 21 -> 22; CRLF additive (6769 -> 6778), 0 bare LF,
  no BOM. Output: appH-spliced-r1.tex.
- cert226_r1.py: out-of-repo compile certificate, scratch dir OUTSIDE the repo. FIRST RUN FAILED one
  NEW probe ('strictly weaker than regularity': 0) - diagnosed via probe-diag2.txt: pdftotext extracts
  the 'st' ligature of 'strictly' as 's<sqrt>strictly' in this build's fonts (a pdftotext artifact,
  NOT a manuscript problem; the compile itself was clean). Probe replaced by the ligature-free
  'weaker than regularity at' (same sentence). SECOND RUN: CERT226R1 PASS - pdflatex/bibtex/pdflatex/
  pdflatex rc=[0,0,0,0]; 0 undefined citations/references; 0 multiply defined; 0 Overfull \hbox
  (total 0, >2pt 0, max 0.000pt - right-margin discipline satisfied); 575 pages; all 10 NEW probes
  present (count 1); all 4 present-controls present (item-223 teeth clause, item-224 conditional,
  anchor, item-221 scoping); all 9 ABSENT probes absent book-wide with bytes-level injection teeth
  firing; git diff --check rc=0 with the injected trailing-space control FIRED (rc=2). Note:
  'unconditionally' (1 hit) and 'arbitrary profiles' (2 hits) occur in PRE-EXISTING unrelated text,
  so they are payload-level guards only, exactly as recorded for 'for arbitrary profiles' in
  cert224_r3.py.
- Scratch trees removed (pk._rm, read-only-aware); the leftover diagnostic tree from the first
  certificate run removed the same way.

## M4 - verification pack and proposal

- verify_direct_sum.py: the focused re-runnable pack (item-224 convention): 25 checks, ALL PASS
  (verify_run_r1.txt) - 16 predicates + 9 positive controls, each control a fault injection that
  flips the predicate (V1-ctl drho = -2/t2 != 0 for A = p0/S+1; V2-ctl the rescaling has constant A;
  V3-ctl an exact form's loop integral is 0; V4-ctl the angular profile has 0 metric violations;
  V5-ctl a wrong-sign metric prediction fails; V5b-ctl the teeth direction is not null; V6-ctl
  lambda=0 leaves Ap = q0 != 0 and dal[0,1] = 2q0 != 0; V6b-ctl the angular profile is a solution;
  V7-ctl the teeth profile fails H_SA). Run: python -I proposals/226.../verify_direct_sum.py.
- proposal-r1.md written (all required sections). Outcome class: BOTH (a) replacement hypothesis with
  working proof AND precise bounded no-go/classification. Payload earned and integrated-pending
  (insert-only). Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; Missing step
  (delta-S_D = 0) untouched; no label changes; no closure by scope; input (I) stays a hypothesis.
