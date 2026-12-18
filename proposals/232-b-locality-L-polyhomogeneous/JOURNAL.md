# JOURNAL - item 232, round 1 (append-only)

## 2026-12-16 chunk 1: pins + frontier edge
- Pins VERIFIED (sha1/bytes): appH-microscopic-proofs.tex 969868f3...0b44 1353883 OK;
  ch17-agenda.tex 76e2d8bf...6e34 39763 OK; reports/ledger.md 380d3c72...869f 1127420 OK;
  frontier.yaml 9af42260...cb49 3180338 OK. Tree not moved.
- MILESTONE.md read. Triggers noted; trigger 1 (derive an important remaining step for B) is the aim.
- Frontier edge block extracted to _edge_block.txt (chars 2052784-2056518). Key content:
  - named_as: review-216-r2 Open avenues item 2 verbatim: "Prove L for l_n - n l_1 with coefficients
    that jump across the slice, via a polyhomogeneous expansion on the blow-up of Sigma. This would make
    the general-direction area/log statement unconditional in the bosonic sectors."
  - requires_symbols: small-s expansion of l_n[eps c--] - n l_1[eps c--] for coefficients jumping across
    the slice through Sigma, bosonic sectors.
  - missing_inputs: (i) no source proves the expansion; scout 20261214-0446 Route 1 finds no paper with
    an interface through the edge stratum, self-adjoint extension must be named; (ii) the choice of
    extension at Sigma is a prescription not recorded as fixed.
  - state untried, rank 9, RULE-1 flag: c-- = 0 directions already attain every (A,Y,Z) value, so
    success only makes the general-direction statement unconditional; does NOT close Problem B.
  - post143: item 217 extended I-parity count to Dirac sectors (I lifted by gamma5, odd Clifford rank
    breaks count), Dirac half of L now inside same assumption; expansion itself still missing.
    post225/post226: rank 9 confirmed, first alternate for item 227.
- Next: gating re-derivation (ch17 + Problem-B ledger entry + Missing step), appH L2856-2927,
  216/217/218 reviews, scout 20261215-1733.
## chunk 2: gating sources read (appH)
- Problem B ledger entry (appH L2199-2234): Status OPEN, Priority CRITICAL PATH, Completion
  PROGRAMME CONDITIONAL. Missing step (L2225-2234) two clauses: (1) derive delta S_D=0 for
  allowed fixed-volume variations from microscopic dynamics; (2) establish the area contribution
  and its relation to the EMERGENT metric without presupposing it or the ch5 split; relating the
  scaffold response to the emergent metric "still requires a specified map between them".
- appH L2871, L2911, L2961, L2983, L2998, L3015: all end "Problem~B remains open and PROGRAMME
  CONDITIONAL" (matches orchestrator's L2911 claim).
- Item-216 paragraph "The reduced density matrix along directions that break the reflection of
  the slice" = appH L2963-2983. Key structure:
  * L2964: rho_D = reduced state on wedge x1>0 of slice x2=0 prepared by H-; c = first-order
    change of the Gaussian coefficient fields (rho, rho K^{mu nu}, rho Theta^{ls} d_l Theta_{mu nu});
    ell_n[c] = first-order insertion on the cover, one proper-time limit per operator;
    d/dt ln Z_n = -ell_n[c] (background), -ell_n (doubled data for rho_D).
  * L2966-2970: P (chart+matrix reflection), R_pi, I = R_pi o rotation by pi of (x3,x4);
    parity decomposition c = c++ + c+- + c-+ + c--; epsilon = +-1 on H_-/H_+;
    ell_n[doubled] = ell_n[c++] + ell_n[eps c--], ell_n[c] = ell_n[c++].
  * L2972-2977 (c-- = 0): replica data of rho_D and background agree to first order at EVERY
    order in cutoff; first hypothesis DERIVED for rotation-invariant directions incl. those
    breaking reflection; every (A,Y,Z) value attained (RULE-1 flag source).
  * L2979 (c-- != 0): the hypothesis to prove (call it L): the unbounded-as-s->0 part of
    ell_n[eps c--] - n ell_1[eps c--] is sum of s^{(d-2)/2} (d<2) and ln s (d=2), each times
    integral over Sigma of monomials of total dimension d in jets at Sigma of c and background,
    derivative+connection=1, endomorphism=2. Bosonic: I multiplies dim-delta jet by (-1)^delta,
    monomial d by (-1)^d; difference is I-odd => only odd d survive => no LUV^2 term (d=0) and
    no ln s term (d=2). Odd-d terms (incl. one of order LUV) allowed, not computed; finite term
    unconstrained. Dirac: Clifford odd rank breaks count; Dirac part keeps first hypothesis.
  * L2981: lattice check (P=diag(1,-1), R_pi=-1) for n=2,3.
- Item-217 paragraph "Dirac fields and the reflection of the slice" = appH L2985-2998:
  * P* = P o (rotation by pi of (1,2) plane of matrix index); gauge transformations select P*
    (L3005-3009, item 218); spinor lifts; gamma5 lifts I; L2994: "The lift of I is gamma_5 ...
    multiplies Clifford rank r by (-1)^r ... parity count holds for the Dirac part. Under the
    locality assumption stated there, applied to the Dirac part, the combination
    ell_n[eps c--] - n ell_1[eps c--] has no term of order LUV^2 and no logarithmic term for
    every n_D, including (6,2). A mass term or gamma5 phi would break this count."
  => frontier post143 claim CONFIRMED from current text: Dirac half of L is inside the SAME
  assumption (item-217 paragraph), not excluded. Mass/Yukawa terms break it.
- Item-218 paragraph L3000-3015: gauge transformations select P* (c=+-1); OS reconstruction
  condition selects P* (positive reflected forms); rho_D with P* is the reduced density matrix
  under that condition.
- Next: ch17 criterion; reviews 216 r1/r2, 217 r2, 218 r2; scouts.

## chunk 3: gating verdict + reviews + scouts + ledger
- ch17 re-derived (L121-137, L693-735, L671-676): critical path = A,B,C,D1,E,F,G-derived,N
  (items 1-8, N at L730-733). B closure: fixed-volume tensor-block stationarity from the
  microscopic action + specified map g^(0)->g + no pre-existing metric; conformal-only = subcase.
  ch17 L674-676: B/F derivations invoking ass:dictionary DERIVED only after A. MATCHES orchestrator state.
- Problem B ledger (appH L2199-2234) + all item-215/216/217/218 status lines: OPEN / CRITICAL PATH /
  PROGRAMME CONDITIONAL (live L2911 etc.). Chain 4 (A) PARKED: scout 20261215-1733 Task 4 L88:
  "no route reaches the Missing step ... Chain 4 remains parked; do not manufacture an A edge". VERIFIED.
- Dependency (item-227 record, standing, frontier post227 chain-3 note): "the B Missing step second
  clause CONSUMES the ass:emergent-op discharge (proposal-r2 L328-333; appH L5092-5095; ch08 L313-314)".
  The locality-L edge does NOT consume that discharge: L is a locality statement inside the Poisson chart
  (cover operator); its success makes the existing general-direction statement unconditional (RULE-1 flag).
  No redirect. Item 232 = chain-3 head attack edge, state untried, rank 9. Proceed.
- review-216-r2 Open avenues item 2 (verbatim, read): "Prove L for ell_n - n ell_1 with coefficients
  that jump across the slice, via a polyhomogeneous expansion on the blow-up of Sigma. This would make
  the general-direction area/log statement unconditional in the bosonic sectors." r1 item 2 same.
  review-217-r2 avenue 3: "Prove L, now including the Dirac part." review-218-r2 avenue 6: "Locality
  assumption L." All confirmed.
- review-216-r2 scope: "Not independently verified: the analytic existence of the expansion in L
  (stated as an assumption); the Dirac sectors (excluded)." -> L existence is THE missing analytic input.
- proposal-216-r2 L73/L77 (the verified parity machinery): I-oddness: "ell_n[eps (I c)_--; I bg] =
  -ell_n[eps c_--; bg], and C_n inherits the oddness" (exact, every n, every s); parity count: "a jet
  of dimension delta has I-parity (-1)^delta componentwise, so a monomial of dimension d has parity
  (-1)^d. The functionals Lambda_d are universal local expressions, and C_n is I-odd. Therefore
  Lambda_0 = Lambda_2 = 0 and Lambda_1 is free."
- Ledger ## 216/## 217 read (L6182-6262): open-step wording matches reviews. ## 218 header at L6262.
- Scout 20261214-0446 Route 1 (read IN FULL, L22-71): leads GKV hep-th/0101105 (transmittal boundary
  conditions), Mazzeo-Vertman arXiv:1103.0448 (analytic torsion, edges, Friedrichs heat kernel),
  BDV arXiv:1105.5119 (heat operator mapping properties, blown-up heat space), Vertman arXiv:1301.7290
  (edge Laplacians, algebraic bc, exotic terms), Fursaev Phys.Lett.B334(1994)53 (cone singularity
  heat coefficients), Ketterer math/0701383 (snippet only). "The two families do not meet. Nobody in
  the verified set treats an interface hypersurface that passes through the edge or conical stratum."
  Concrete sub-step: model operator -d_r^2 - r^-1 d_r + r^-2 L_J, L_J Sturm-Liouville on S1_alpha with
  piecewise-constant jump at two antipodal points; spectrum and extension at r=0 explicit; record new
  exponents. Constraints: Vertman non-Friedrichs exotic terms -> NAMCG must name its extension.
  Feasibility: moderate for model-class theorem; low for general. NOT a breakthrough (coefficients left).
- Scout 20261215-1733: routes target the item-222 clause-(1) gap (differential elimination / Groebner
  cover / graded induction), NOT this target. Task 4 = the A-park record. No L-relevant route. Noted.
- Design settled (see chunk 4): model-class expansion + parity mechanism verification.

## chunk 4: model design + Check A done
- MODEL M (settled): cross-section = flat cone C_n: metric dr^2 + n^2 r^2 dpsi^2, psi in [0,2pi),
  uniformizing coord w = r e^{i psi} on the n-sheeted branched cover (covering map w -> w^n to the
  base normal plane; base angle = n psi mod 2pi). Record convention verified: "G and g_rho are conical
  with the same angle 2pi n" (appH L2303); total angle 2pi n; angular momenta m in Z (integer,
  single-valued e^{im psi}), radial Bessel order |m|/n ("the branch regular at m=0", appH L2330).
  Interface (slice preimage): 2n rays psi = k pi/n, k=0..2n-1; epsilon alternates on the n H_-
  intervals (length pi/n each). I on the cover: psi -> psi + pi/n (lift of chart inversion; = R_pi on
  the cross-section; I = R_pi o rot34 with rot34 on (x3,x4)); P: psi -> -psi; sectors shift k -> k+1
  under I. 4D model = C_n x R^2_parallel (product; flat parallel factor; constant endomorphism E from
  dimension-2 background data). Data u = epsilon-profile x jets.
- KEY STRUCTURAL FACTS derived (to verify numerically):
  (F1) cone diagonal kernel K(s;x,x) is psi-INDEPENDENT (rotational symmetry: diagonal identifies a
       point with itself); all diagonal derivative kernels too (m <-> -m pairing kills odd-in-m sums).
  (F2) => any local insertion Tr[a e^-sO] with a of zero angular mean vanishes identically in s;
       I-odd data (delta=0 jet components) have zero angular mean over the 2n alternating sectors.
  (F3) exact cone kernel via the Gaussian Hankel transform:
       K = (1/(2pi n r r')) sum_m e^{im dpsi} (1/2s) e^{-(r^2+r'^2)/4s} I_{|m|/n}(r r'/2s)
       (normalization to be fixed numerically by semigroup/delta checks).
  (F4) near-tip scaling: K(s; sqrt(s) x, sqrt(s) x) = s^-1 K(1; x, x): the front-face ("blow-up of
       Sigma") scaling limit; corrections (r^2/s)^{j/2n}-type = indicial roots fixed by the
       cross-section spectrum (scout Route 1 items 2-4 confirmed structurally).
  (F5) record surface term (appH L2305-2306): Tr e^-sO|_n - n Tr e^-sO|_1 = trI (1/12)(1/n - n)
       A_G(Sigma)/(4 pi s) + O(s^0): smooth-coefficient cone anomaly; the universal factor (n - 1/n)
       matches c_B(n) = (pi/3)(1-n^2)/n of Solodukhin (70) quoted at appH L2397.
- verify232_r1.py Check A PASS 5/5 (output saved): A1 resolvent<->proper-time (scipy.quad, rel 1e-15);
  A2 power dictionary exact (d=0 -> smin^-1 = Lambda^2; d=1 -> smin^-1/2 = Lambda; d=2 -> -ln smin);
  A3 parity selection (covariance + homogeneity => Lambda_0 = Lambda_2 = 0, Lambda_1 free).
- NEXT: Check B (F1-F4 numerical: kernel normalization, semigroup, diagonal psi-independence,
  scaling); Check C (insertion traces: vanishing for I-odd alternating data, teeth for I-even,
  graded expansion extraction, covariance identity); Check D (n=1 plane interface counterpart).

---
## ORCHESTRATOR SURGERY + HANDOFF RECORD (2026-12-16, ~18:05)

DEATH: the original researcher agent (a271e157cb68406ac) died twice on the
tool-echo pattern. Its final message leaked the B1b -> B1b-i Edit as text
instead of executing it; a grounded resume re-emitted the identical leak with
0 tool uses. The agent is stuck on the leak anchor and was abandoned.

SURGERY (orchestrator, byte-exact application of the agent's own leaked patch):
- verify232_r1.py: applied the leaked B1b -> B1b-i replacement verbatim.
  PRE : 9,897 B, sha1 prefix dad244a3eaef (old coarse B1b cone-trapz check,
        tol 5e-3; the old block is preserved verbatim in the death record).
  POST: 10,083 B, sha1 f2d84a418d3ffc432eb166b4c0b17ba431994610.
  Verified: old B1b block gone; B1b-i present (2 occurrences); iv( count 2->5;
  py_compile OK; file remains LF (206 LF, 0 CRLF).
  The B1b-i check is the agent's re-derived exact Weber-type mode-wise radial
  semigroup composition identity, g_nu(s;x,y) = (1/2s) e^{-(x^2+y^2)/4s}
  I_nu(xy/2s), composing to g_nu(s+t;x,y), tol 1e-9. NOT yet run.

CURRENT SCRIPT STATE (verify232_r1.py, POST):
- check_A: A1 resolvent<->proper-time, A2 power dictionary (exact, sympy),
  A3 parity selection. (Check A PASS 5/5 as of the 17:38 output.)
- check_B: B1a n=1 flat-kernel, B1b-i mode-wise radial semigroup (NEW),
  B1c diagonal psi-independence, B1d f_n limits, B1e small-z fractional.
- __main__ runs check_A() + check_B(); prints "VERIFY232-R1 A+B".
- verify232_r1_output.txt (524 B) is STALE (Check A only, 17:38).

REMAINING WORK (for the continuing agent):
1. Run the script; confirm Check A still 5/5 and B1b-i passes (rel < 1e-9).
   Save full stdout to verify232_r1_output.txt. If B1b-i fails, fix it.
2. Add Check C (insertion traces: vanishing for I-odd alternating data,
   teeth for I-even, graded expansion extraction, covariance identity) -
   small increments, run after each.
3. Add Check D (n=1 plane interface counterpart) - same discipline.
4. Extend __main__ as checks are added.
5. Write proposal-r1.md section by section (each Write/Edit <= 50 lines),
   updating this JOURNAL after each section.

DEATH MITIGATION (binding for the continuing agent): never emit a tool call as
text; every Edit/Write/Bash must be a real tool_use block. Incremental writes
<= 50 lines. Append to this JOURNAL after every work chunk. If context fills,
the LAST action must be a small JOURNAL append, then stop.

---
## ORCHESTRATOR SURGERY #2 + HANDOFF (2026-12-16, ~18:15)

CONTINUATION AGENT (a15f1cb71f4d517e2) ran the script and re-derived the B1b-i
identity by hand, then died leaking the fix Edit (0 applied). Its findings:
- Run result 9/11: A1/A2/A3 + B1a/B1c/B1e PASS; B1b-i FAIL (worst rel 8.51e-7
  vs tol 1e-9); B1d FAIL (|f20-1| ~ 1.6e-4 at z=1e-8 exceeds the 1e-6 tol).
- B1b-i identity is EXACT - Weber's second exponential integral:
  int_0^inf dz z e^{-p^2 z^2} I_nu(a z) I_nu(b z) = (1/2 p^2) e^{(a^2+b^2)/4p^2}
  I_nu(a b / 2 p^2),  with p^2 = (s+t)/(4 s t), a = x/2s, b = y/2t.  Substituting,
  the exponents combine to -(x^2+y^2)/4(s+t) and the Bessel argument to
  xy/2(s+t) = the RHS. So the 8.5e-7 was fixed-grid trapezoid discretisation
  (~(h/w)^2 for a 4001-point grid over a Gaussian of width ~2/sqrt(p^2)),
  NOT a math error.
- B1d: the failing sub-condition is f_n(0)=1 via f20 at z=1e-8, but the leading
  fractional term 2(z/2)^{1/2}/Gamma(3/2) ~ 1.6e-4 at z=1e-8 exceeds the 1e-6
  tol - the expectation was inconsistent with the model's own small-z structure
  (the very term B1e verifies). Fix: test the limit at z=1e-16 (fractional
  correction ~1.6e-8 there).

SURGERY #2 (orchestrator): applied the agent's leaked B1b-i quadrature fix
verbatim (trapezoid -> scipy.integrate.quad, epsabs=0 epsrel=1e-12, limit=300,
integrand captured via a default-arg closure). VERIFIED by running the script:
- B1b-i now PASS, worst rel 8.68e-16 (machine precision - the identity is exact
  and the quad resolves it).
- Script now 10/11: A1/A2/A3 + B1a + B1b-i + B1c + B1e PASS; B1d still FAIL
  (the agent's pending fix - NOT applied by the orchestrator; it is verification
  logic, left to the continuing agent).
- py_compile OK. verify232_r1.py POST-surgery2: 10,451 B, sha1
  7cf8686ae872c30125c2bb3ddd5cbf7e5f825997 (LF preserved).
- verify232_r1_output.txt is STALE (9/11, pre-fix); re-run after the B1d fix.

REMAINING WORK (for the continuing agent):
1. Fix B1d: change the f20 sample to z=1e-16 (per the diagnosis above) so the
   f_n(0)=1 sub-condition tests the true limit; re-run -> expect 11/11, save
   full stdout to verify232_r1_output.txt.
2. Add Check C (insertion traces: vanishing for I-odd alternating data, teeth
   for I-even, graded expansion extraction, covariance identity) - small
   increments, run after each.
3. Add Check D (n=1 plane interface counterpart) - same discipline.
4. Extend __main__; re-run; keep the output current.
5. Write proposal-r1.md section by section (each Write/Edit <= 50 lines),
   INCLUDING the Weber's-second-exponential-integral derivation for B1b-i (the
   script comment references it). Update this JOURNAL after each section.

DEATH MITIGATION (binding): never emit a tool call as text; every Edit/Write/
Bash must be a real tool_use block. Incremental writes <= 50 lines. Append to
this JOURNAL after every work chunk. If context fills, the LAST action must be
a small JOURNAL append, then stop.

## chunk 5 (continuation agent): B1d fix applied -> 11/11
- B1d: f20 sample changed z=1e-8 -> z=1e-16 per surgery-#2 diagnosis; tol 1e-6 -> 1e-7
  (leading fractional term 2(z/2)^{1/2}/Gamma(3/2) ~ 1.6e-8 at z=1e-16, next term
  z^{2/n}=1e-32 negligible; at z=1e-8 the term is 1.6e-4, so the old 1e-6 test
  contradicted B1e). Comment + label + format string updated. py_compile OK.
- verify232_r1.py POST: 10,874 B, sha1 d2ca550dfe77274b586367d2e02c15d0789f4794 (LF).
- Full run: 11/11 PASS (A1,A2x3,A3,B1a,B1b-i worst rel 8.68e-16,B1c,B1d,B1e x2).
  Output saved: verify232_r1_output.txt (full stdout, current).
- B1d values: f1=1.000000000, f2(300)=2.000000, f3(300)=3.000000, f2(1e-16)=1+O(1.6e-8).
- NEXT: Check C (insertion traces). First: read appH L2955-3020 exact L statement
  to fix the grading law Check C must verify.

## chunk 6 (continuation): Check C started - C0+C1 green
- Read appH L2950-3029 IN FULL (exact L statement L2979 + Dirac L2994): grading law
  fixed: "I multiplies a jet of dimension delta by (-1)^delta and a monomial of
  dimension d by (-1)^d, and only odd d survive"; eps o I = -eps; combination
  ell_n[eps c--] - n ell_1[eps c--] has no LUV^2 (d=0) and no ln s (d=2) term.
  Read JOURNAL in full (18055 B). Pins re-verified by run: script 10874 B
  d2ca550d... 11/11 before edits.
- Probe: f_n(z)-n = machine-zero for z>=30 (-2.5e-10 at z=10; 0 at z=30..600,
  n=2,3) => cone-defect integrals compactly supported (x<~5.5), f_cone safe.
- verify232_r1.py edits (byte-surgery python, LF preserved, py_compile after each):
  Check C header comment; helpers eps_sector/psi_grid/f_diag_safe/insertion_trace
  (T[s](a) = int n r dr dpsi a f_n(r^2/2s)/(4 pi n s); sector-aligned midpoint
  psi grid Ns=300/sector; radial quad epsabs 1e-12 epsrel 1e-10, tip points at
  sqrt(2s)*{0.5,1,2,4}, rmax=8); check_C with C0 (grid invariant under
  psi->psi+pi/n) + C1 (a = eps_n b, b I-invariant random Fourier modes m=2kn:
  T=0 for n=2,3, 3 trials, s=0.05,0.3,1; worst |T|/T_|a| = 2.41e-17).
  __main__ now runs check_A+check_B+check_C, prints "VERIFY232-R1 A+B+C".
- Run: 13/13 PASS. Script now 16778 B, sha1 3daf6df4ef79...
- NEXT: C2 teeth (I-even nonzero; almost-odd cos(n psi)+0.2(1+cos(2n psi)) =
  0.2*T_const nonzero), C3 graded expansion (A_delta = n Gamma((delta+2)/2)/(8pi)
  exact; B_delta = (2^{delta/2}/4pi) J_delta, J_delta = int x^{delta+1}(f_n(x^2)-n)dx;
  residual R(s)/s^{delta/2+1} -> const), C4 covariance (T[a o I]=T[a] and
  T[a o I]=-T[a] for a=eps_n b => T[a]=0). Then full run + output save + journal.

## chunk 7: C2 teeth green + insertion_trace bugfix
- C2a (I-even nonzero + equals angular-mean trace) and C2b (almost-odd tooth
  T = 0.2 T_const; odd leading mode alone = 0) initially FAILED (worst 1.8e3):
  BUG in insertion_trace: a(r,psi).sum() on a psi-INDEPENDENT a returns a scalar
  (numpy 0-d .sum()), undercounting the angular integral by the grid count.
  FIX: av = np.broadcast_to(np.asarray(a(r,psi),float), psi.shape) then av.sum()*dw.
  C1 was unaffected (its data are psi-dependent arrays).
- Re-run: 15/15 PASS. C2a worst |Te-Tmean|/Tmean = 2.91e-16; C2b worst 1.06e-15.
- NOTE: one run died with "OpenBLAS error: Memory allocation still failed after
  10 retries" (transient thread pressure, not the change); re-run with
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 works. Reproduction pack should use
  the capped invocation.
- verify232_r1.py now 19338 B, sha1 d69515cabf1e... (LF, py_compile OK).
- NEXT: C3 graded expansion (A_delta = n Gamma((delta+2)/2)/(8pi); B_delta =
  (2^{delta/2}/4pi) J_delta; J_delta = int_0^inf x^{delta+1}(f_n(x^2)-n)dx by quad
  on [0,8], integrand machine-zero for x>5.5 since f_n-n ~ 0 for z>=30; assert
  |f_n(z)-n|<1e-14 at z=30,45,64; T(s) at s=1e-2,3e-3,1e-3,3e-4; check
  (i) s*T(s) -> A_delta, (ii) (T-A/s)/s^{delta/2} -> B_delta within O(s),
  (iii) R(s)/s^{delta/2+1} -> const); then C4 covariance; then full run + output.

## chunk 8: C3 graded expansion green (C3a0,C3a,C3b,C3c) - 19/19
- First C3 attempt FAILED (worst 4.09e-1): FOUR self-consistent normalization bugs
  in my C3 block (C3a passed vacuously because trace and prediction shared the
  1/2pi error). Arbitrated numerically (direct D(s) quad, two substitution
  forms, T(3e-4)=2499.7778 = A/s + B): the insertion trace normalization is
  T = (1/(2s)) int r^{delta+1} e^{-r^2} f_n(r^2/2s) dr (measure dmu = n r dr dpsi
  gives int dpsi = 2pi, cancelling the kernel's 1/(4 pi n)); corrected:
  (1) c3_trace prefactor /(4pi s) -> /(2s);
  (2) A_delta = n Gamma((delta+2)/2)/4  (was /(8pi));
  (3) Jint power x^{delta+pw} -> x^{delta+1+pw}  (J_delta = int x^{delta+1}(f_n-n));
  (4) B_delta = 2^{delta/2} J_delta  (was (2^{delta/2}/4pi) J_delta);
  residual: R = -2^{delta/2+1} s^{delta/2+1} K_delta + O(s^{delta/2+2}),
  K_delta = int x^{delta+3}(f_n(x^2)-n)dx.
- C3c first attempt FAIL: resolvability threshold 1e-9|T| miscalibrated (delta=2
  at s=3e-3: R=7.3e-9 vs threshold 2.5e-7; true noise floor 1e-12|T|=2.5e-10,
  R resolved 29x; q_R agreement 0.9% across s confirms). Fixed to 1e-11|T| and
  upgraded C3c to compare q_R(s2) against closed form -2^{delta/2+1}K_delta.
- Run 19/19 PASS. Verbatim values (reproduction pack):
  A: n=2: 0.5, 0.44311346, 0.5 (delta=0,1,2); n=3: 0.75, 0.66467019, 0.75.
  J: n=2: -0.125 (= -1/8 exact), -0.06649038, -0.046875 (= -3/64 exact);
     n=3: -0.22222222 (= -2/9 exact), -0.11725020, -0.08230453.
  B: n=2: -0.125, -0.09403160, -0.09375 (= -3/32 exact);
     n=3: -0.22222222, -0.16581683, -0.16460905.
  qB(3e-4) worst rel 5.00e-4; q_R(3e-4 or 3e-3) vs -2^{d/2+1}K: relK
  2.5e-4..3.9e-3 (n=2 q_R limits 0.09375=3/32, 0.1128379, 0.15625=5/32 exact;
  n=3: 0.1646091, 0.1975984, 0.2731291).
  C3a worst |sT-A|/A over grid 2.94e-3 (at s=1e-2, correction B s^{d/2+1}/A).
- verify232_r1.py now 25035 B, sha1 d901377da584... (LF, py_compile OK).
- NEXT: C4 covariance (C4a isometry T[a o I]=T[a] generic data; C4b eps_n-odd
  triple: pointwise a o I = -a, T[a o I] = -T[a] (linearity), T[a o I] = T[a]
  (isometry) => T[a]=0). Then full run, save verify232_r1_output.txt, journal.
  Check D and proposal-r1.md are LATER RUNS - do not start them.

## chunk 9 (FINAL for this run): Check C COMPLETE - 21/21, STOP here
- C4a (isometry T[a o I]=T[a], generic data): worst 3.02e-16.
  C4b (eps_n-odd triple: pointwise a o I = -a at random points; T[a o I]=-T[a]
  linearity; T[a o I]=T[a] isometry => T[a]=0): worst 2.97e-17.
- Module docstring updated (Check A/B/C summaries + capped-thread run line).
- FINAL STATE: verify232_r1.py 29356 B, sha1
  749792e670101d4fcec6c99619290a7fafb037f7 (LF, py_compile OK).
  verify232_r1_output.txt 3899 B, sha1
  906ded1642cad2df8bf38477fd14522d5b333a3c - CURRENT, full stdout,
  "VERIFY232-R1 A+B+C: 21/21", 21 PASS / 0 FAIL.
- Reproduction: cd repo root;
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python
  proposals/232-b-locality-L-polyhomogeneous/verify232_r1.py
  expect: exit 0, last line "VERIFY232-R1 A+B+C: 21/21". (-v prints C3/C4
  tables incl. A, J, B, qB(3e-4), q_R, -2^{d/2+1}K per (n,delta).)
- Check C verdict: the insertion-trace reduction of L is verified at model
  level: (1) I-odd alternating data give identically vanishing insertion
  traces (C1, machine precision 2.4e-17); (2) teeth: I-even and almost-odd
  data give nonzero traces with exact predicted values (C2a 2.9e-16, C2b
  1.1e-15); (3) graded expansion extracted with closed-form coefficients
  (C3a A_delta, C3b B_delta = 2^{delta/2}J_delta, C3c residual exponent;
  worst rel 5e-4..9.1e-3, all O(s)-consistent); (4) covariance identity
  (C4a/C4b) - the trace-level counterpart of the A3 Lambda_0=Lambda_2=0
  selection. Scope limit (for proposal-r1): these are MODEL checks on the
  maximally symmetric cone cover; the general-direction L statement remains
  a locality ASSUMPTION (appH L2979) - Check C verifies the mechanism and
  the grading law, not the assumption's analytic existence (review-216-r2:
  that existence is the missing analytic input; scout 20261214-0446 Route 1:
  self-adjoint extension at Sigma not recorded as fixed).
- Bugs found+fixed this chunk-set (all in my own new C3 block, C1/C2/C4
  unaffected after the insertion_trace broadcast fix of chunk 7): trace
  prefactor, A_delta, Jint power, B_delta (chunk 8); C3c resolvability
  threshold (chunk 8). No pre-existing recorded work was modified.
- REMAINING (LATER RUNS, not started): Check D (n=1 plane interface
  counterpart); proposal-r1.md section by section (<=50-line writes, journal
  after each). Do not start them in this run.

## chunk 10 (fresh continuation): pins re-verified + proposal-r1.md STARTED
- PINS ALL MATCH (re-verified by sha1sum/stat this run):
  appH 969868f3...0b44 / 1353883; ch17 76e2d8bf...6e34 / 39763;
  ledger 380d3c72...869f / 1127420; frontier 9af42260...cb49 / 3180338;
  verify232_r1.py 749792e6...b037f7 / 29356; verify232_r1_output.txt
  906ded16...a3c / 3899 (21/21, "VERIFY232-R1 A+B+C: 21/21"). proposal-r1.md ABSENT before this run.
- Sources re-read live this run (not from journal memory):
  * appH L2850-2929, L2950-3029 IN FULL; L2197-2236 (Problem B ledger entry).
  * review-216-r2 L109-116 (Open avenues item 2 verbatim confirmed);
    review-217-r2 L116-123 (avenue 3); review-218-r2 L114-121 (avenue 6).
  * proposal-216-r2 L68-82 (I-oddness + parity count quotes confirmed).
  * scout 20261214-0446 Route 1 L20-75 (read IN FULL).
  * _edge_block.txt (frontier edge record) read in full.
  * verify232_r1.py: docstring L1-27, cone_kernel L112-132, f_cone L135-147,
    eps_sector/psi_grid/f_diag_safe/insertion_trace L264-302, check_C head L305-321.
- LITERATURE VERIFIED LIVE (WebFetch arxiv.org/abs):
  * Mazzeo-Vertman arXiv:1103.0448 VERIFIED: "Analytic Torsion on Manifolds
    with Edges", Adv. Math. 231 (2012) 1000-1040. Abstract confirms heat kernel
    for the FRIEDRICHS extension of the Hodge-Laplacian on incomplete edge
    spaces via geometric microlocal analysis.
  * Vertman arXiv:1301.7290 VERIFIED: "Heat-trace asymptotics for edge
    Laplacians with algebraic boundary conditions", J. Anal. Math. 125 (2015)
    285-318. Abstract confirms algebraic self-adjoint extensions + "exotic
    phenomena in the heat trace asymptotics" in the non-Friedrichs case.
  * Bahuaud-Dryden-Vertman arXiv:1105.5119 VERIFIED for the paper's SUBJECT
    ("Mapping properties of the heat operator on edge manifolds", algebraic bc
    at the edge singularity) BUT the abstract does NOT mention a blown-up heat
    space -> the scout's "via the blown-up heat space" sub-claim is NOT
    independently verified. Record that caveat.
  * Gilkey-Kirsten-Vassilevich hep-th/0101105 VERIFIED: "Heat trace asymptotics
    with transmittal boundary conditions and quantum brane-world scenario",
    Nucl. Phys. B601 (2001) 125-148. The scout's further claim ("only the
    leading symbol is assumed continuous") is NOT verified.
  * NONE of the four is in bib/namcg.bib (grep: only FursaevMiele1997 and
    FrolovFursaev1997, different papers). Fursaev Phys.Lett.B334(1994)53 and
    Ketterer math/0701383 NOT independently verified this run.
- DISCREPANCY FLAGGED (frontier edge block + orchestrator brief carry STALE
  appH line refs): edge block says item-216 at "appH L2906-2927" and item-215
  at "L2856-2905"; orchestrator brief says "item-215/216 paragraphs
  (~L2856-2927)". CURRENT TREE: paragraph map by grep of ^\paragraph{ is
  2825 sector mixtures / 2873 mixed-component directions / 2913 first-order
  log Sigma-functional (= item 215: defines A,Y,Z at L2916-2918, two
  hypotheses at L2914, (6,2) at L2955-2959, closer L2961) / 2963 reduced
  density matrix along reflection-breaking directions (= item 216, L2963-2983)
  / 2985 Dirac fields (= item 217, L2985-2998) / 3000 conjugate of half-space
  state (= item 218, L3000-3015) / 3017 nearest published statements.
  Proposal uses the CURRENT line numbers and flags the drift.
- proposal-r1.md: CREATED with title + "## Result" (section i headline).
  Next: "## Target and status", then Source reading, Research and reasoning
  (with Weber derivation), Claim classification, Proposed changes,
  Verification scripts, Decisions Taken, Milestone, Status-label rec,
  Author decision needed, Remaining open step, Gatekeeper instructions.

## chunk 11: proposal-r1.md sections (i) done + Source reading done
- "## Target and status" written: edge verbatim (review-216-r2 item 2), Problem
  B ledger label re-derived from appH L2202-2205 + Missing step L2225-2234,
  ch17 critical-path set A,B,C,D1,E,F,G-derived,N (L121-137/L671-676/L693-735),
  chain-4 parked (scout 20261215-1733 Task 4), every B result PROGRAMME-
  CONDITIONAL (closer sentences L2961/L2983/L2998/L3015), edge does NOT
  consume ass:emergent-op discharge, rule-1 flag restated.
- "## Source reading" written: digest + targeted reads; digest STALE for appH
  (digest hash 240743d601d0 vs working-tree pin 969868f38088..., dirty-chapters:
  yes) so not relied on; full read table; no unreadable files; 3(c) full scan
  NOT triggered (no definition/assumption/scope/status change proposed).
- Line-number discrepancy FLAGGED in the proposal: frontier edge block +
  dispatch brief carry stale appH refs (L2906-2927 / L2856-2905 / ~L2856-2927);
  current paragraphs are 2913 (item 215), 2963 (item 216), 2985 (217),
  3000 (218), 3017. Quoted TEXT still matches verbatim.
- proposal-r1.md now 5782 B + this section; ~150 lines.
- NEXT: "## Research and reasoning" (setup/notation + model M + Check A +
  Check B with the Weber derivation + Check C), then Claim classification,
  Proposed changes, Verification scripts, Decisions Taken, Milestone,
  Status-label rec, Author decision needed, Remaining open step, gatekeeper.

## chunk 12: proposal-r1.md "## Research and reasoning" DONE (setup/notation + model M + Check A + Check B + Check C)
- Setup/notation: appH L2963-2983 setting; rho_D/ell_n/c definitions (L2964);
  P,R_pi,I, epsilon, the first-order identity (L2968); L quoted VERBATIM from
  L2979; grading law quoted VERBATIM from L2979; Dirac extension L2994 quoted;
  proposal-216-r2 L73/L77 parity machinery quoted.
- Model M: cross-section flat cone C_n; convention cross-checked LIVE against
  appH L2303 ("G and g_rho are conical with the same angle 2 pi n") and L2330
  ("With the branch regular at m=0"); surface-term record at appH L2305-2306
  also confirmed live. Model declared a RESEARCHER CHOICE, maximally symmetric,
  not a manuscript object.
- Check A described from the code (read L38-96): A1 random SPD 5 draws,
  eigenmode quadrature; A2 exact sympy power dictionary d=0,1,2; A3 symbolic
  4x4 system covariance+homogeneity => Lambda_0=Lambda_2=0, Lambda_1 free.
- Check B described; WEBER DERIVATION RE-DERIVED FROM SCRATCH this run and it
  is EXACT. Correction to the JOURNAL chunk-4/surgery-#2 shorthand: the two
  Gaussians must be pulled out SEPARATELY (e^{-x^2/4s} and e^{-y^2/4t}), not as
  e^{-(x^2+y^2)/4s}; then p^2=(s+t)/(4st), a=x/2s, b=y/2t, prefactors
  (1/4st)(1/2p^2)=1/(2(s+t)), Bessel argument ab/2p^2 = xy/2(s+t), and
  x^2: -1/4s + t/(4s(s+t)) = -1/4(s+t); y^2: -1/4t + s/(4t(s+t)) = -1/4(s+t).
  Total exponent -(x^2+y^2)/4(s+t) = RHS. Identity for every nu.
- C3 COEFFICIENTS RE-DERIVED INDEPENDENTLY from (**): T[s]=(1/2s)int r^{d+1}
  e^{-r^2} f_n(r^2/2s) dr; A_delta = n Gamma((delta+2)/2)/4 CONFIRMED;
  B_delta = 2^{delta/2} J_delta with J_delta = int x^{delta+1}(f_n(x^2)-n)dx
  CONFIRMED (via z=r^2/2s then z=x^2, e^{-2sz}=1-2sz+...);
  residual -2^{delta/2+1} s^{delta/2+1} K_delta, K_delta = int x^{delta+3}(...)
  CONFIRMED. All three match the chunk-8 corrected values and the recorded
  output. Not copied from the script.
- *** COSMETIC INCONSISTENCY FOUND IN verify232_r1.py (NOT fixed - pin must
  stay): the Check-C header comment block at L250-255 still carries the
  PRE-chunk-8 normalisations "A_delta = n Gamma((delta+2)/2)/(8 pi)" and
  "B_delta = (2^{delta/2}/(4 pi)) J_delta". The EXECUTABLE code (L433,
  L470-471: A = n*gamma((delta+2)/2)/4.0; B = 2.0**(delta/2.0)*Jint(...)), the
  module docstring (L18-19) and the C3 derivation comment (L393-400) all carry
  the CORRECTED forms, and the recorded output values match the corrected forms
  (n=2: A = 0.5, sqrt(pi)/4=0.4431, 0.5). Comment-only staleness; no
  recomputation needed. FLAGGED to the gatekeeper; the one-line comment fix is
  recorded as an optional follow-up. NOT applied this run (would break the
  749792e6 pin and the 906ded16 output pin).
- proposal-r1.md now 23744 B / 440 lines.
- NEXT: Claim classification; Proposed changes; Verification scripts (repro
  pack); Decisions Taken; Milestone; Status-label rec; Author decision needed;
  Remaining open step; Gatekeeper instructions. Check D NOT started (per brief).

## chunk 13: proposal-r1.md Claim classification + Proposed changes + Verification scripts DONE
- "## Claim classification": 17-row table, every statement tagged
  established / conditional / input / conjecture / unresolved. Key rows:
  L itself = locality assumption/supplied input; analytic existence of L =
  UNRESOLVED (the missing input); grading law = established derivation
  (216-r2 L77) re-verified at model level; A3 selection = established
  derivation; model M = researcher choice; Check A/B = established identities
  verified; C1/C2/C4 = established AT MODEL LEVEL; C3 closed forms =
  established derivations independently re-derived; the 4 lit records =
  established (verified live); the "nobody treats an interface through the edge
  stratum" absence claim = NOT independently verified; the edge-calculus ->
  NAMCG mapping = conjecture/mechanism (scout's own, "mine and not a theorem").
  Two invalid-inference guards stated (chart cone != emergent metric; L not
  inserted into any calculation).
- "## Proposed changes": NO manuscript change proposed (verification record;
  a model-level numeric check is a consistency check, rule 3). Two recorded
  findings instead: (1) the extension is not free - model M's kernel is the
  Friedrichs-type branch regular at m=0 (appH L2330), and Vertman's
  non-Friedrichs exotic terms (arXiv:1301.7290, verified) show a different
  extension changes the expansion, sharpening the edge's missing_input (ii);
  (2) the obstruction is located (not parity, not normalisation, not expansion
  shape - it is operator existence with slice-jumping coefficients). Plus a
  DRAFT snippet clearly marked NOT ANCHORED / NOT FOR INTEGRATION, with the
  insert-before anchor VERIFIED UNIQUE: "\paragraph{Dirac fields and the
  reflection of the slice (conditional; not closure).}" at appH L2985
  (grep -c = 1). The closer sentence occurs 22 times, so it is not an anchor.
- "### Scope limits" (orchestrator item v): rule-1 flag; Problem B stays OPEN/
  CRITICAL PATH/PROGRAMME CONDITIONAL; no closure by scope; L analytic
  existence NOT recorded as fixed (review-216-r2 + scout 20261214-0446 Route 1
  both stand); bosonic sectors only; spacetime remains emergent.
- "## Verification scripts" + REPRODUCTION PACK written. RE-RAN the script
  THIS RUN at the pins: 21/21, exit 0, every numeric invariant IDENTICAL to
  the recorded output (B1b-i 8.68e-16; C1 2.41e-17; C2a 2.91e-16; C2b 1.06e-15;
  C3a 2.94e-03; C3b 5.00e-04; C3c 9.08e-03; C4a 3.02e-16; C4b 2.97e-17).
  Pins unchanged after the run: script 29356 B 749792e6... (LF, 0 CRLF,
  565 LF); output 3899 B 906ded16....
- STALE COMMENT recorded (not fixed): verify232_r1.py L250-255 carries the
  pre-chunk-8 A_delta /(8pi) and B_delta (2^{d/2}/4pi); code L433/L470-471 and
  docstring L18-19 carry the corrected forms; output matches the corrected
  forms. One-line comment fix left undone so both pins stay auditable.
- proposal-r1.md now ~34 KB. NEXT: Decisions Taken; Milestone assessment;
  Status-label recommendation; Author decision needed; Remaining open step;
  Special instructions for the gatekeeper. Check D NOT started.

## chunk 14 (FINAL): proposal-r1.md COMPLETE - all 13 sections written
- Remaining sections appended: Decisions Taken (8 routine decisions, each with
  the rejected alternative); Milestone assessment = ROUTINE, no trigger
  (MILESTONE.md read in full this run: trigger 1 needs a DERIVED step - we
  verify L's consequence on a model, not L; trigger 2 no no-go; trigger 3 no
  merged claim wrong - the only defect is a stale comment inside this proposal
  folder's own script; triggers 4/5 n/a. MILESTONE.md L24-25 lists
  "consistency checks, toy-model calculations" as routine, so this is correctly
  routine and is NOT inflated); Status-label recommendation = NONE, critical-
  path set re-derived live (ch17 CRITICAL PATH at L123/140/330/378/395/404/
  475/498, D at L344+L740; appH 8 CRITICAL labels L16/2203/3023/3259/4303/
  4556/5793/6439 + 3 OPTIONAL L6004/6130/6275 = A,B,C,D1,E,F,G-derived,N and
  H,I,J; agrees with CLAUDE.md rule 1); Author decision needed = NONE;
  Remaining open step (5 items: analytic existence of L = the missing input,
  scout model-class sub-step, Check D optional, d=1 Sigma-datum, comment fix);
  Special instructions for the gatekeeper (scope, 6 must-not-assert items,
  5 re-check items).
- FINAL FILE: proposals/232-b-locality-L-polyhomogeneous/proposal-r1.md,
  44608 B, 766 lines. sha1 recorded below after the run.
- NO Check D performed (per dispatch). NO manuscript file touched. NO git
  write. NO file outside proposals/232-b-locality-L-polyhomogeneous/ created
  or modified.
- DONE. Stop here.
