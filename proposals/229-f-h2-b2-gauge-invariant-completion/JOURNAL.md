# JOURNAL - item 229, round K=1

## Plan (frozen at start)

Target: edge F.h2-b2-gauge-invariant-completion (gap F, chain 5, rank 22).
Two parts, one package:

- Part A: gauge-covariant elimination of the B_2 channel. Decide by derivation
  whether delta-W = -LUV^2 (d sigma)^2/(pi^2 (v+sigma)^2) survives a
  gauge-covariant treatment of the a-integration (Faddeev-Popov with the
  completely-broken slice, or background-covariant effective action).
  Success criterion at proposal-r2.md L280-283 of item 228.
- Part B: full new LUV^2 (d sigma)^2 content: endomorphism channel (B_2^2/O_a,
  established C-r) PLUS cross channel 2 B_1 B_2 / O_a whose first-order part
  (coefficient d sigma / r) contributes (d sigma)^2-type terms via the
  heat-kernel a_2 of a first-order-derivative operator.

Steps:
1. [ ] Journal created (this file).
2. [ ] Read item-228 proposal-r2.md (bounded chunks) - foundation C-p..C-u,
   success criterion L280-283, payload anchor L335-343.
3. [ ] Read item-228 review-r2.md (bounded chunks) - finding 2 (Part B
   requirement), task 9 (breakthrough weight).
4. [ ] Read ledger tails ## 227, ## 228; frontier edge by grep.
5. [ ] Read manuscript anchors: ch03 L87-88, L214-217, L220-245, L281-283;
   appH L4927-4930, L4946-4954, L4969-4977, L5092-5096; ch17 L671-676.
6. [ ] Derive Part A: FP determinant for a under the broken slice; decide
   survival/cancellation; check stabilizer triviality by machine if cheap.
7. [ ] Derive Part B: heat-kernel a_2 for the mixed first-order+endomorphism
   operator; compute the full LUV^2 (d sigma)^2 coefficient.
8. [ ] verify229_r1.py with parameter coverage + positive controls; save output.
9. [ ] Payload adjudication; write proposal-r1.md (incremental chunks <=50 lines).
10. [ ] Final pins + return summary.

## Milestones

- (pending)
- 2026-12-16: all input pins verified MATCH (proposal-r2 0ed33cf8/35390 B,
  review-r2 082691f5/20213 B, appH 969868f3/1353883 B, ch17 76e2d8bf/39763 B,
  ch03 97f4fd9c/38011 B, ledger 9fd5d30e/1106853 B, frontier 5ef33211/3062537 B;
  ch08 read live). Ledger ## 227 (L6967-7029) + ## 228 (L7030-7142) read;
  frontier edge F.h2-b2-gauge-invariant-completion (L4756-4777) read;
  ch03 L87-88/L214-217/L220-228/L233-237/L240-245/L281-283 read;
  appH L4920-4981/L4981-5100 read; ch17 L671-676 read; ch08 L284-315 read.
- Strategy locked (see plan above): Part A = unitary-gauge completion
  (phi=sI slice is a GLOBAL gauge for the radial orbit, stabilizer trivial,
  no FP ghosts because gauge-orbit directions have nonzero quadratic norm
  since Phibar is not gauge-invariant; FP route must agree by invariance of
  the full measure; item-228 computation is already in unitary gauge);
  B_2 vertex itself gauge-COVARIANT (U(N)xU(N) chiral symmetry of Tr(aP)
  makes ds*Im Tr(aP) invariant; the pure-internal gauge-variant piece is
  exactly removed by the gauge-fixing determinant); verdict: SURVIVED.
  Part B = cross-channel first-order part: operator X_mu = ds_mu/r - i a_mu;
  a_2 first-order coefficient Q = -i(Tr c2 - (1/2)c1^2) with c2 = ds^2/r^2,
  c1 = -2i ds^2/r^2 = -2 c2; Q = -3 i ds^2/r^2 (per channel, matrix form
  Q = -3i (ds^2/r^2) 1); 16 channels (8x4x... -> 16 = 8x2? fix in script);
  a_2 cross content: 6 Q^2 + 0 (c1,Q cross term absent: Tr c2 = Tr Q/(-3i)...
  check in script); d sigma^2 content = 6*9 (ds^2/r^2)^2 * channels * ...
  -> compare with endomorphism channel 32 ds^2/r^2; full content = sum.

- 2026-12-16 MID-DERIVATION (before scripting): read verify228_r2.py
  Sections G+H (conventions: Wfull = ds*I + dP - i r a - i a P, Tr over
  internal 4x4, one Lorentz slot, O_a = r^2*1 algebraic, H4a/b residual
  -(ds^2/r^2)Tr(P^dag P)). KEY DERIVATION (mine, to be machine-checked):
  full a-elimination residual = -(B1+B2)^dag O_a^-1 (B1+B2) with source
  J_mu = i(r d_mu P - ds_mu P) = i r (d_mu - ds_mu/r) P; residual
  = -(X_mu P)^dag (X^mu P), X_mu = d_mu - ds_mu/r. Bare kinetic +
  residual = (dP)^dag(ds/r)P + (ds/r)P^dag(dP) - (ds^2/r^2)P^dag P
  (kinetic cancels = the r1 cancellation, now derived with the FULL
  source). Integration by parts (exact, boundaryless): the two
  first-order pieces cancel, leaving the ENDOMORPHISM
  -(d_mu(ds^mu/r))Tr(P^dag P) = [(ds)^2/r^2 - (d^2 sigma)/r]Tr(P^dag P).
  ADD the B2^2 endo-channel -(ds^2/r^2)Tr(P^dag P) (C-q/H4b): the
  (ds)^2/r^2 pieces CANCEL EXACTLY. Full new endomorphism content:
  delta-O = -(d^2 sigma)/r * 1  -- NO (d sigma)^2 term.
  CONSEQUENCE: item-228 delta-W (endo channel only, C-r) is exactly
  cancelled by the cross-channel first-order part (review-r2 finding 2).
  The full new LUV^2 (d sigma)^2 content of the H2-relaxed action is
  ZERO within the item-228 class. Part A verdict: delta-W does NOT
  survive the full (gauge-covariant = unitary-slice, see strategy above)
  elimination; the cancellation is exact and gauge-slice-independent
  (it is an identity of the quadratic form, not a gauge artifact).
  STILL TO CHECK: (i) the ds-independent tadpole/cross terms do not
  feed a (ds)^2 piece at the same order; (ii) the a-determinant carries
  no (ds)^2 (C-f says ln-LUV volume only -- re-derive); (iii) the
  (d^2 sigma)/r remnant: its LUV^2 content via the linear-in-E mechanism
  is a d^2-sigma-type (not (d sigma)^2) term -- classify honestly.

- 2026-12-16 CROSS-CHECK of the cross-channel (TWO routes, found a
  discrepancy to resolve by machine):
  Route 1 (complex sources): J_mu = i(r d_mu P + ds_mu P^dag) [CORRECTED
  source: the B2 piece is i ds P^dag, NOT -i ds P -- first-pass error
  caught]. Cross residual = -(2 ds_mu/r) Re Tr(P d^mu P) = -(ds_mu/r)
  d_mu[Tr(U^2)-Tr(W^2)] (a = X+iY, P = U+iW real components).
  Route 2 (real-component completing the square, per slot): residual_mu
  = (2 ds_mu/r)[<W,d_mu W> - <d_mu U,U>] - (ds_mu^2/r^2)Tr(P^dag P)
  with <A,B> = Frobenius sum A_ki B_ki; <W,dW>-<dU,U> = (1/2)d[Tr(W^TW)
  - Tr(U^TU)]. These two routes disagree in structure (Tr(P dP) trace-
  product vs Frobenius Tr(W^T dW)); one of them has an algebra slip.
  ALSO: B_1 real-component form: B1 = 2r[Tr(Y dU) - Tr(X dW)] per slot
  (verified N=1 by hand: 2r(dU Y + W dX)... needs machine check).
  RESOLUTION PLAN: verify229_r1.py Section A does the FULL real-component
  completing-the-square at n=2 with symbolic entries (NO trace/frobenius
  ambiguity): S2 = Tr(dP^dag dP) + r^2 Tr(a^dag a) + B1 + B2 (all four
  real-component slots), complete the square in ALL 2n^2 a-components,
  extract the residual EXACTLY, then (i) identify channels (B1^2 kinetic
  cancellation, cross, B2^2 endo), (ii) integrate the first-order part by
  parts symbolically, (iii) sum the endomorphism pieces and test whether
  the (ds)^2/r^2 pieces cancel. Controls: item-228 H4a identity must be
  reproduced (B2-only residual -(ds^2/r^2)Tr(P^dag P)); the r1 truncated
  model must give kinetic cancellation with zero cross/endo (control).

- 2026-12-16 SECTION A GREEN + CROSS-CHANNEL RESOLVED (machine).
  verify229_r1.py Section A: 7 PASS + 2 CTRL-FIRED, exit 0.
  (i) A2 = A3: entry-wise completing-the-square residual EQUALS the
  complex-source residual const - Tr(J^dag J)/r^2 with J = i(r dP + ds P^dag)
  and Tr(J^dag J) = sum |J_ik|^2 the HERMITIAN norm (fsq of real+imag parts).
  (ii) A1c/A1d: brute-force numeric minimiser residual = symbolic residual at
  two points (seed 229 default; seed 971 off-default v=2/5, sigma=-3/10,
  ds=-1/2). (iii) A4: source identity B1+B2 = Tr(J^dag a + a^dag J) with
  B1 = 2r[<dU,Y> - <dW,X>] (FROBENIUS pairings; dP^dag = dU^T - i dW^T),
  B2 = 2 ds Im Tr(aP). Controls fired: bilinear sum J_ik^2 (=Tr(J^T J)) !=
  Hermitian norm; holomorphic Tr(J J) != Hermitian norm.
  CROSS-CHANNEL SETTLED: the correct cross-channel of the residual is
  -(2 ds_mu/r)[Tr(U d_mu U) - Tr(W d_mu W)] -- TRACE pairing (matrix trace
  Tr(U dU) = sum U_ik (dU)_ki), NOT the Frobenius pairing of the route-2
  cross-check entry above. Route 1 (complex source) was CORRECT after the
  source correction J = i(r dP + ds P^dag); route 2 (Frobenius <W,dW>-<dU,U>)
  had a transpose slip. Machine (A2 = A3) is the arbiter.
  SUPERSEDES the MID-DERIVATION cancellation hypothesis (entry above):
  the cross-after-IBP is NOT -(d_mu(ds^mu/r))Tr(P^dag P) (which would cancel
  the B2^2 channel). Correct: Tr(U d_mu U) = (1/2) d_mu Tr(U^2), so
  cross = -(ds_mu/r) d_mu[Tr(U^2)-Tr(W^2)] (total derivative up to the
  x-dependence of ds_mu/r); IBP gives the endomorphism
  E_cross = (box sigma/r - ds^2/r^2) diag(T,-T) with T = transposition
  involution on internal indices (U-block +T, W-block -T). tr(E_cross) = 0
  (TRACELESS: tr T - tr T = 0). The (ds)^2/r^2 pieces do NOT cancel the
  B2^2 channel; the B2^2 endomorphism -(ds^2/r^2)Tr(P^dag P) SURVIVES with
  its item-228 value (delta-O = -(ds^2/r^2)*1, tr = -32 ds^2/r^2, C-r).
  B2 CONTRIBUTION TO LUV^2 (d sigma)^2 = ZERO, by two independent facts:
  (a) the antisymmetric first-order part of the cross drops from the
  effective action (the Gaussian integral sees the SYMMETRIC fluctuation
  operator; the one-loop determinant is (1/2)Tr ln O_sym);
  (b) the symmetric part of a first-order operator b^mu d_mu is
  -(1/2) d_mu b^mu (ZEROth order), here the traceless E_cross; toy-model
  check O = -d^2 + 2b d + b' + c has quadratic form int f'^2 + c f^2 (the
  2bd+b' part is a total derivative), symmetric part -d^2 + c, NO b^2 term.
  So the review-r2 finding-2 "b^2 content not excluded" concern is RESOLVED:
  the b^2-type term does not enter the symmetric operator's heat kernel.
  PART A VERDICT: delta-W = -LUV^2 (d sigma)^2/(pi^2 (v+sigma)^2) SURVIVES
  the gauge-covariant elimination (not cancelled by the cross channel; the
  gauge structure is consistent -- to be machine-checked in Section E:
  trivial stabilizer, completely-broken slice, FP ghost = volume term).
  PART B: full new LUV^2 (d sigma)^2 content = item-228 B2^2 endomorphism
  channel value; cross channel contributes zero; finding 2 resolved.
  STILL TO DO: Section B (channel decomposition, reproduce item-228 H4a/b),
  Section C (IBP identity + tracelessness at n=2,3), Section E (gauge
  analysis), controls, summary line; proposal-r1.md; payload adjudication.
==========================================================================
[229-r1 FINAL] SCRIPT GREEN + PAYLOAD SHIPPED+CERTIFIED + PROPOSAL WRITTEN
==========================================================================
verify229_r1.py: Sections A-E complete. python -I run exit 0.
  SUMMARY pass=20 fail=0 controls_fired=6. stdout byte-identical across
  re-runs (cmp clean), saved to verify229_r1_output.txt (3374 B).
  A0-A4: a-elimination residual three ways (A2=A3 Hermitian-norm; A1c/
  A1d brute-force numeric at seed 229 + off-default seed 971 v=2/5,
  sigma=-3/10, ds=-1/2; A4 source identity B1+B2). B1-B4: channel
  decomposition (B1^2=-fsq(dP) cancels const; cross=-(2 ds_mu/r)
  [Tr(U dU)-Tr(W dW)] TRACE pairing; B2^2=-(ds^2/r^2)Tr(P^dag P);
  item-228 H4a/H4b reproduced). C1-C3: cross = total derivative; IBP
  endomorphism E_cross=(box sigma/r - ds^2/r^2) diag(T,-T) TRACELESS at
  n=2,3. E1-E5: stabilizer trivial; gauge covariance under corrected law
  delta A = d alpha + i[alpha,A]; B2 gauge-variant under U(1) shift;
  Goldstone orbit i r alpha != 0; ghost op i r*1 ds-independent = volume
  term. Controls all FIRE: A-CTRL1/A-CTRL2 (wrong norms), CTRL-1 (r1
  truncation B2==0), CTRL-2 (wrong gauge-law sign), CTRL-3 (same-sign
  block trace 2n != 0), CTRL-4 (wrong r power).
PAYLOAD: SHIPPED, FULLY CERTIFIED. payload_src_r1.tex (2487 B LF; 2492 B
  CRLF). gen_payload_229_r1.py: PRE pin 969868f3... (1353883 B, matches
  the item-228-verified pin) MATCH; guards CLEAN; 22 positive controls
  FIRED; BACKSLASH-SURVIVAL diff {}; splice_before POST 5024cff6...
  (1356375 B = PRE + 2492); ANCHOR/payload count 1 in POST. Compile
  certificate (out-of-repo scratch, removed by kit): CERT PASS;
  pdflatex;bibtex;pdflatex;pdflatex rc=[0,0,0,0]; undefined refs 0;
  multiply-defined 0; Overfull hbox >2pt = 0 (max 0.000pt); probe
  "Gauge-covariant completion..." = 1; git diff --check rc=0; injected
  trailing-space control FIRED.
VERDICTS: Part A delta-W = -LUV^2 (d sigma)^2/(pi^2 (v+sigma)^2) SURVIVES
  the gauge-covariant elimination (gauge-invariant Schur residual;
  completely-broken slice; volume-term ghosts; corrected gauge law).
  Part B: full new LUV^2 (d sigma)^2 content = B2^2 endomorphism channel;
  cross-channel first-order part = ZERO (total derivative -> traceless
  E_cross; symmetric-operator determinant -> no b^2 term); review-r2
  finding 2 DISCHARGED. Problem F remains OPEN / CRITICAL PATH /
  PROGRAMME CONDITIONAL; missing step (discharge ass:emergent-op)
  untouched; delta-W is a candidate ingredient, NOT a derivation
  (sigma-running, equals the recorded induced value only at sigma=0).
proposal-r1.md: WRITTEN (547 lines, 42566 B, sha1 1f6c892b...). All 14
  required sections + Artifacts footer. Four temp-file header joins
  (## Decisions Taken / ## Milestone assessment / ## Status-label
  recommendation / ## Artifacts) fixed to start their own lines.
MILESTONE: candidate trigger 1 (item-228 review pre-stated: "If avenue 1
  proves survival in a gauge-covariant treatment, that package is the
  breakthrough candidate"); deferred to gatekeeper; limits stated (delta-W
  sigma-running, not a derivation of the missing step, PROGRAMME-
  CONDITIONAL). STATUS-LABEL: NONE (F stays OPEN). AUTHOR-DECISION: none.
  RESEARCHER-DECISION: none open (review-r2 findings 1-2 mechanical, both
  applied: finding 1 via E2/CTRL-2, finding 2 via Part B).
FINAL PINS (r1 head frozen below):
  proposal-r1.md                1f6c892b19ad9d1303b2b4246e5159fe737f8eb6    42566
  verify229_r1.py               d25d1a2ab659009e3dbec75568cb74647dde836c    21908
  verify229_r1_output.txt       607f9bbe348f84bb5efa9d654d0597214f802d82     3374
  gen_payload_229_r1.py         cd6b1479196b96f30d542cf8149a58b6dc3a84d5     2924
  gen_payload_229_r1_output.txt 37aa384446707af4493579168791b82bed6915b9     1158
  payload_src_r1.tex            910377cb91529b8c2da7cd8a64302cdcfab5cd30     2487
  appH-spliced.tex              5024cff6f3cc94f6e48c5bf1a9044c271da71e06  1356375
  cert229_r1_output.txt         6c1c9288e0e252f0b034b113b75fced44e81915b      707
No files outside proposals/229-f-h2-b2-gauge-invariant-completion/ were
changed. No git write command run. Compile-cert scratch was outside the
repo and removed by the kit.
[r1 head frozen]

============================================================
R2 SECTION (item 229, round K=2) - appended after r1 head frozen
sha1(5a22a227986f299ad69ed5d6d721ef057691ee28) / 14444 B
============================================================
VERDICT: review-r1.md REJECT | MILESTONE none | FLAGS RESEARCHER-DECISION
| PROGRESS first | OPEN 1/1. review-r1.md pin c67cb789... / 19595 B VERIFIED.
ALL r1 pins re-verified at 12:4x (see task brief; all match).
PLAN (per brief):
 1. Read review-r1.md IN FULL (bounded chunks <=150 lines).
 2. Resolve RESEARCHER-DECISION: expect (c) = FP computation first, then
    payload recording outcome; confirm after reading gatekeeper framing.
 3. FP computation (relaxation 1): slice gauge, 16 orbit dirs / 32 real
    phi, ghosts+weights, full determinant (d sigma)^2 content within the
    item-228 H2-relaxed class. Machine-check every load-bearing step in
    verify229_r2.py with positive controls + off-default params.
 4. Record ESTABLISHED part-B/structural facts by P-/E-/C- label (no
    re-proof); F1/F2/F3 dispositions; survival = OPEN unless FP settles.
 5. Payload: ship only via full chain (gen_payload_229_r2.py + guards
    w/ positive controls + payload_src_r2.tex + appH-spliced + CERT),
    or record NO PAYLOAD with reasons.
 6. proposal-r2.md with all 14 sections; verify output txt; journal per
    milestone; final pins.
DEATH-RESISTANCE: incremental writes <=50 lines; bounded reads <=150
lines; journal one-liner per milestone; clean partial-exit protocol.
12:50 review-r1.md READ IN FULL (78 lines, 3 Read chunks). F1 blocking
(false survival mechanism, 3 refutations); F2 major (tautological ghost
check); F3 minor (wording). Established: Part B + Part A structural facts.
RESEARCHER-DECISION options (a)/(b)/(c), gatekeeper recommends (c).
Next: read proposal-r1.md structure (labels) + item-228 proposal-r2 L280-283/
L335-343 to ground the FP computation setup.
12:55 proposal-r1.md L134-243 re-read (setup, A/B/C/E sections, sign
chain). Setup: W_mu = ds.I + dP - i r a - i a P; S_2 quadratic in a;
residual = const - Tr(J^dag J)/r^2, J = i(r dP + ds P^dag); channels
B_1^2 (cancels const), cross (total deriv, traceless), B_2^2 = -(ds^2/r^2)
Tr(P^dag P). F1: J not adjoint-covariant. Next: item-228 proposal-r2
criterion + anchor + hypothesis class.
13:05 item-228 proposal-r2 L270-375 read: avenue-1 criterion L280-283
(prove/disprove delta-W survives gauge-covariant elimination, e.g. FP
with completely-broken slice explicit); payload anchor L335-343 (anchor
"Problems~B, C, D and~F remain open." appH L5098; conditional; no new
label/cite; sigma-running + gauge caveats verbatim; PROGRAMME-
CONDITIONAL kept). FP setup design started (in head): P-decomp into
Hermitian (16 physical, n^2) + anti-Hermitian (16 Goldstone/orbit,
n^2) for Mat_n(C); orbit tangent at bg (dP,da)=(ir alpha, d alpha);
slice F=P_ah=0 valid (M^gh=ir 1 invertible, r!=0); ghosts field-dep
via P only; a-integration over full u(n) needs care re orbit directions
in a. Next: read 228 review-r2 + appH missing-step + ch03 defs to fix
conventions before coding.
13:20 ch03 defs + appH L4550-4577 (Problem F ledger+Missing step verbatim)
+ appH L4927-5045 (recorded mechanism) read. KEY: appH L4985-5030
recorded H2-fixed scaffold computation ALREADY splits 32 real phi into
16 Hermitian (E_H, m^2=lam v^2) + 16 anti-Hermitian (E_K, m=0 Goldstone)
and finds (d sigma)^2 has NO LUV^2 piece there. verify229_r1 Section E
conventions read (al generic complex; E3 uses a->a+c*1 real shift).
Reality-condition analysis in progress: U=e^{i alpha}, alpha Hermitian
for U(n); a anti-Hermitian consistent w/ A->UAU^dag-i(dU)U^dag BUT
n=1 U(1) sub-case needs care (-i(dU)U^dagger = d theta * 1 Hermitian
vs anti-Hermitian claim) -> must pin the real form of a from the
manuscript before FP count. Next: grep manuscript for gauge group of
Omega / reality of A_mu (ch05/ch08), then design verify229_r2.py.
13:40 CRUX FINDINGS (from appH L4577-4640 + ch05 L256 + reality algebra):
(a) appH L4604-4640 "Gauge-group dependence of the scalar block" IS the
completely-broken slice made explicit (H2-fixed): G_int sub U(4); orbit
dK = alpha v (alpha in Lie alg); for U(4) "16 - dim G_int = 0" remaining
anti-Hermitian dirs; gauge condition K=0 has FIELD-INDEPENDENT Jacobian
at vacuum; remaining Phi-Phi block = 16 real H components m^2=lam v^2.
This is exactly avenue-1's required slice, but for the H2-FIXED scalar
block (A_mu unspecified, no dynamical a, mixing "not evaluated").
(b) REALITY CONVENTION: D Phi = dPhi - i A Phi, Phi->U Phi (U=e^{i alpha},
alpha Hermitian) => A->UAU^dag - i(dU)U^dag; -i(dU)U^dag is HERMITIAN,
so the Hermitian A-space is preserved => a is HERMITIAN (n^2 real/slot),
NOT general complex. Item-228/verify229_r1 used a = X+iY (general
complex, 2n^2 real) - DISCREPANCY to record.
(c) B2 vertex = 2 ds Im Tr(aP) = 2 ds Im Tr(aK) for Hermitian a (couples
to anti-Hermitian/Goldstone K ONLY; Tr(aH) real, Tr(aK) pure imaginary).
Consistent with ch05 L256 "A_mu mixes only with the anti-Hermitian part
of dPhi". On the slice K=0: B2 = 0.
(d) CONSEQUENCE: B2^2 channel (a-elim) for Hermitian a = -(ds^2/r^2)
Tr(K^dag K) (K block ONLY, not full P). For U(4) K is entirely gauge
orbit (appH (a)); slice K=0 removes it => B2^2 channel CANCELS =>
delta-W_gf = 0 (COMPLETE cancellation) for Hermitian a. For complex a
(item-228): B2^2 = -(ds^2/r^2)Tr(P^dag P), slice-restricted = half.
Either way delta-W does NOT survive unchanged (r1 claim refuted);
precise outcome (0 vs half) depends on reality convention; manuscript-
consistent (Hermitian, compact U(4)) gives 0.
NEXT: write verify229_r2.py to machine-check (c),(d) + ghost op (honest
E5) + orbit count + slice transversality, n=2,3 symbolic + controls.

## r2 milestone 3 (verification clean; pins; payload adjudication)
- verify229_r2.py FINAL: sha1 d3a716879304625d4754af691eb97c48908ab8c1 / 22,949 B. Fixes this round: FP1b logic (dA_a = dal + i[al,Aah] is NEITHER hermitian nor anti-hermitian: [al,Aah] hermitian for al herm, Aah ah, so i[al,Aah] anti-hermitian; hermitian part = dal != 0; also fixed a Matrix==0 scalar-comparison bug -> entry-wise), F3 corrected (B1 = -ir Tr(dP^dag a - a^dag dP), the degree-2 extraction of Tr(W^dag W); two routes to S2(v_g) = 2 ds r Tr(al dal): (i) t-scaling W(t v_g) = ds I + r t^2 dal al, linear terms cancel; (ii) decomposed, r^2 pieces cancel pairwise; matches review-r1 F3 formula exactly; numeric at review point (28/15)Tr(alpha) = 28/5 (n=2), 56/5 (n=3)), NUM block (3 off-default points: seed-229 regime v=3/2 sig=-1/5 ds=2/3; review point v=2 sig=1/3 ds=2/5; seed-971 regime v=2/5 sig=-3/10 ds=-1/2), CTRL-6 (wrong-B1 formula control), tv real=True (Poly needs conjugate collapse), alcrd/dalcrd captured, FP5a/c why strings bounded at background level per F2.
- verify229_r2_output.txt: sha1 6c7db53cd9953200fe9a4be4f1aec06a0e594f68 / 6,287 B; SUMMARY pass=44 fail=0 controls_fired=12; exit 0; byte-identical on re-run (cmp). sympy 1.14.0, Python 3.11, python -I.
- r1 pins re-verified unchanged: review-r1 c67cb789/19,595; proposal-r1 1f6c892b/42,566; verify229_r1 d25d1a2a/21,908; r1 output 607f9bbe; gen_payload_r1 cd6b1479; gen-out 37aa3844; payload_src_r1 910377cb; appH-spliced 5024cff6; cert-out 6c1c9288. Journal r1 head (first 14,444 B) = 5a22a227 FROZEN (verified by head -c | sha1sum).
- Manuscript pins re-verified: appH 969868f3.../1,353,883 (matches r1 PRE pin); ch17 76e2d8bf...; ch05 eec25107...; ch03 97f4fd9c....
- Anchor reads this round: appH L4556-4572 (F status OPEN/CRITICAL PATH/PROGRAMME CONDITIONAL + Missing step verbatim); L4590-4637 (H2-fixed limits; gauge-group dependence paragraph: U(4) "different compact-symmetry model", 16-dim G_int=0, K=0 slice, Jacobian field-independent at vacuum, discrepancy recorded not resolved); L4805-4876 (compact U(4) branch: "Assume A_mu is a Hermitian U(4) connection" L4813; Phi=vI+H+iY; derivative mixing Y<->A_mu L4830-4831; FP operator I_16, complex ghost pair w=-2 L4834-4838; A_mu and ghost determinants "not evaluated here" L4839-4843; H-block N0=16, A1=8/3, A2=-8/3 lam v^2); L5075-5104 (item-228 payload NOT integrated; "Problems~B, C, D and~F remain open." at L5098 is pre-existing text, also at L5263); ch03 L215-216 (D=partial-iA) + L276-297 (Phi->Omega Phi Lambda; consistency with P-i VERIFIED this round: D=partial-iA + Phi->U Phi forces A'=UAU^dag - i(dU)U^dag, no discrepancy); ch05 L252-260 (A_mu mixes only with anti-Hermitian part of dPhi); ch17 L666-679 (A-gating verbatim: "A derivation of B or F that still invokes Assumption~ass:dictionary is DERIVED only after Problem~A is.").
- Payload adjudication: NO PAYLOAD this round. Reasons: (i) the item-228 H2-relaxed class is NOT in the manuscript (grep: no Schur/dynamical-auxiliary content in appH) -> a result paragraph would float without an in-manuscript class definition; class+result in one round exceeds minimal text and mixes two items; (ii) result is partial: matter channel determined (0 hermitian / 1/2 complexified), FP measure/ghost sector unresolved (F2); (iii) review disposition satisfied at proposal level (established fragments recorded in proposal-r2.md; survival OPEN; item-228 record stands as written); (iv) r1 payload never integrated -> no stale manuscript text. Full coherent record (class def + conventions + matter channel + measure) deferred to the FP-measure-completion package.
- NEXT: write proposal-r2.md (14 sections), then final journal pins + return message.

## r2 FINAL (proposal written; folder state)
- proposal-r2.md: sha1 __PSHA__ / __PSIZE__ B; 14 sections complete. Result: matter-channel gauge-fixed (d sigma)^2 content determined (0 Hermitian / 1/2 complexified); r1 survival claim FALSE in both conventions (F1 confirmed, CTRL-4); reality convention established (FP1: Hermitian a for compact U(n), manuscript-consistent per appH L4813); B2 couples to K only (FP2, corroborates ch05 L256 + appH L4830-4831); F2 disposition: background-level ghost content only (FP5a-d), full FP measure/ghost sector UNRESOLVED; F3 wording fixed (S2(v_g) = 2 ds r Tr(al dal) two routes, matches review formula + 28/15 test point); RESEARCHER-DECISION resolved to (c); NO PAYLOAD (class absent from manuscript - grep-verified; result partial; disposition satisfied at proposal level); milestone: routine, no trigger, ordinal 150 not consumed; status labels: NONE affected (F stays OPEN/CRITICAL PATH/PROGRAMME CONDITIONAL); author decision needed: none.
- Folder final state: proposal-r2.md, review-r1.md (frozen), proposal-r1.md (frozen), verify229_r2.py + output (new), verify229_r1.py + output (frozen), gen_payload_229_r1.py + output (frozen), payload_src_r1.tex (frozen), appH-spliced.tex (frozen), cert229_r1_output.txt (frozen), JOURNAL.md (append-only, r1 head frozen at 5a22a227). Helper scripts deleted after use. No files outside proposals/229-f-h2-b2-gauge-invariant-completion/ were changed this round.
- Return message sent to orchestrator.
- r2 FINAL pin completion (the __PSHA__/__PSIZE__ placeholders in the entry above are superseded by this line): proposal-r2.md sha1 0154ceb273262a8c461c196762eaeb57fda5268c / 45,121 B.

- [r2 corrections applied in-pass at review-save time (orchestrator byte surgery, item-226/228 precedent): the gatekeeper's five MINOR required corrections S1-S5 PLUS the recommended S6, applied VERBATIM from review-r2.md's Corrected snippet section (snippets extracted programmatically from the saved verdict, not retyped; every old-string count==1 asserted pre-replacement, every new-string presence and old-string absence asserted post-replacement). S1 (M1): misprinted commutator identity corrected ([alpha,A]^dag = -[alpha,A]; the bullet's own conclusion was right). S2 (M2): Tr(Sa_*) intermediate sign corrected (+2(ds^2/r^2)Tr(K^2) = -2(ds^2/r^2)fsq(K)); the chain's final value was already correct. S3a/S3b (M3): Part B provenance relabelled in two places (proposal-r1 Part B, discharges item-228 review-r2 finding 2 within the class - item-228 itself has no Part A/B structure). S4 (M4): garbled quotation parenthetical repaired to the 16-dim G_int form. S5 (M5): one R8 table row added after the P-i row for the established fragment 'F = Tr(W^dag W) exactly gauge-invariant; the invariance does NOT descend to the degree-2 projected Schur residual' - the true half of the refuted r1 mechanism, required by the review-r1 disposition. S6 (M6, recommended, applied for record accuracy per the disposition's 'optionally S6'): the eq:Phi-transform citation scoped to the internal sector Lambda = 1 (this class's gauge symmetry) at both locations. proposal-r2.md PRE sha1 0154ceb273262a8c461c196762eaeb57fda5268c / 45121 B  ->  POST sha1 91db75db1d57a9f693676c9db813e5c3e50feec9 / 45657 B (+536 B; LF preserved; verify229_r2.py / verify229_r2_output.txt / all frozen r1 artifacts / review-r1.md / review-r2.md untouched - text-only corrections, no script re-run needed). review-r2.md saved at review-save time: sha1 e0bbaddceb7c3bc96c1d144a6cbde753ff4387cf / 34108 B (VERDICT line first; process preamble trimmed; entities unescaped). Item 229 ACCEPTED as a recorded scoped result WITHOUT a further round per review-r2 disposition: NO PAYLOAD, NO integration ordinal consumed (ordinal 150 NOT consumed; accepted counter stays 7; next integrated item = ordinal 150 -> SME scout due after it; periodic 3(a) full scan due at ordinal 153). Bounded no-go recorded with its exact hypothesis class (R8 + the non-extension list); avenue-1 criterion DISPROVEN within the matter channel, settled NEITHER way at full level; item-228 C-u STANDS; trigger 1 NOT fired (survival disproven, not proven); F1/F2/F3 all CLOSED; PROGRESS improving; Problem F stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.]
