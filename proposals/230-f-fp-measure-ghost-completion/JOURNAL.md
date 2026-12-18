# JOURNAL - item 230, round K=1

Protocol: journal-first; one line per milestone with pins (sha1 + size); incremental writes <=50 lines;
bounded reads <=150 lines; never read large files whole.

## 2026-12-16

- J01 folder created; appH pin verified 969868f3808857c3351b1ffa0e6d761311bc0b44 / 1353883 B (matches dispatch).
- J02 pins verified live: ch03 97f4fd9c3ea626606767870ccb8d7a672147d0ac/38011, ch05 eec2510729985aae7fc48614a434c466c6b485a9/16243,
  ch17 76e2d8bfbb938631eae3295fa3caef30097e6e34/39763, item-229 proposal-r2 91db75db/45657, review-r2 e0bbaddc/34108,
  review-r1 c67cb789/19595. All match dispatch. ch03 L214-217 eq:Dmu-Phi confirms D_mu Phi = dPhi - i A_mu Phi acting on the I
  index (LEFT/fundamental action) => gauge law Phi -> U Phi, a -> U a U^-1 - i(dU)U^-1 (P-i re-derived from ch03, sign check OK).
- J03 appH anchors read: L4556-4572 (status+Missing step verbatim), L4602-4637 (gauge-group dependence; L4611-4616 U(4) no
  so(3,1) subalgebra; L4624-4627 16-dim G_int / "for U(4) this is zero"; L4628-4629 field-independent Jacobian at vacuum;
  L4636 discrepancy recorded not resolved), L4809-4843 (compact-U(4) Hermitian block: L4813 Hermitian A; L4815 Phi=vI+H+iY;
  L4830-4831 Y-A mixing; L4831 "linearized unitary gauge Y/v=0, Y eliminated, not integrated"; L4834-4838 I_16 + w=-2 +
  ultralocal; L4839-4843 "not Laplace-type heat-kernel sectors; regulated local contributions not evaluated here"),
  L4925-4979 (recorded mechanism: W_E^(1) supset -(LUV^2/32pi^2)int tr E; L4938 "E contains no derivative of Phibar";
  L4965-4979 composite-metric (ds)^2 = -N0 LUV^2 (ds)^2/(32pi^2 v^2)).
- J04 item-228 class read (proposal-r2 L240-257): H2 relaxed, a integrated exactly (Gaussian, auxiliary), quadratic order,
  one loop, proper-time regulator appH L4940-4945, endomorphism-linear LUV^2 mechanism as heat-kernel mechanism,
  "gauge-fixing and ghost completion NOT performed", pure-trace slice. C-q: B2 has zero Phibar vertices, B2^2/O_a is an
  endomorphism (ds)^2 a / r^2. C-u: B2 gauge-variant, completion may cancel or shift. Anchor spec L335-343 recorded.
- J05 KEY DERIVATION (hand, to be machine-checked): gauge action is LEFT/fundamental on Phi, so the pure-trace background
  rI is NOT preserved: rI -> rU, hence P -> r(U-1)+UP and delta P = i r alpha + i alpha P (matches item-229 R2 at P=0).
  sigma is NOT exactly gauge-invariant at higher order (Hermitian part of i alpha (rI+P) = i[alpha,P]/2, degree 1 in P);
  it IS inert at linear order (R-k stands) - do NOT over-claim exactness.
  FP operator for G=K: M[alpha] = i r alpha + (i/2)(alpha P + P^dag alpha) = i r (1 + L_P/r), L_P(X)=(XP+P^dag X)/2.
  EXACT, all orders in P, ALGEBRAIC (no derivative of any field), and INDEPENDENT OF a (G does not involve a).
  => W_gh = -Tr ln M = -n^2 int ln r - Tr_x tr ln(1+L_P/r): algebraic, no (ds)^2, no LUV^2.
- J06 verify230_r1.py built in groups A-E. Three real bugs found and fixed during the build (all caught by the
  script's own controls, none by assumption): (i) numpy.exp is ELEMENTWISE, not the matrix exponential -- every
  U=exp(i t alpha) had to move to scipy.linalg.expm (CTRL-A1a fires on the elementwise version);
  (ii) `dalpha*Ue` was a Hadamard product, not `dalpha@Ue` (B6a dev 16.7 until fixed);
  (iii) my hand claim "M is diagonal in the E_kl basis" is FALSE for non-diagonal H -- the correct covariant
  statement is spec(M) = i[r+(h_a+h_b)/2] with eigenvectors v_a v_b^dag (C1a/C1b), and tr L_P = n Re Tr P, not
  Re Tr P (C7a; the hand derivation had dropped a sum index).
- J07 vacuous-check sweep: removed 4 `ok(...,True,...)` placeholders and 2 `if False else` dead branches;
  E3a/E3b rewritten as a real block-diagonality + log-det factorisation test on the assembled lattice operator
  (the first attempt's mask zeroed the global diagonal instead of the inter-site blocks); E4 rewritten as a real
  finite-difference Jacobian of Phi = (v+sigma)I + P at two widely separated points.
- J08 FINAL verify run: `python -I verify230_r1.py` exit 0; SUMMARY pass=114 fail=0 ctrl=28; output
  10706 B sha1 ee39d55165a822e526f4b0530c64cfb33d34cb92, byte-identical on re-run; script 31481 B
  sha1 83e63c02b722a9bd5f5c0a01254c39756dae9d14 (pre-clean) -> re-pin after the dead-code clean.
- J08b the pin quoted in J08 was taken before the dead-code clean; the FINAL pins are verify230_r1.py
  695b95b428de20e3d1ecce4314b284ad11efe6b4 / 33139 B and verify230_r1_output.txt
  177bdf13890405640dc0cde2b4c2cf088ad35628 / 11167 B; `python -I verify230_r1.py` exit 0,
  SUMMARY pass=117 fail=0 ctrl=29, zero `if False`, zero `ok(...,True,...)` placeholders, zero non-ASCII.
- J09 **MAJOR SOURCE-READING FINDING.** appH L3691-3732 ("Faddeev--Popov determinants of the pointwise gauge
  sectors of the locked block") ALREADY establishes the structural core of this package, generally:
  L3692-3696 both gauge actions on Phi are POINTWISE (internal Omega by LEFT multiplication, local Lorentz by
  RIGHT), "neither contains a derivative of the transformation parameter"; L3696-3700 "a zeroth-order fixing
  yields a ghost operator that is a field endomorphism rather than a differential operator"; L3716-3721
  "Because M is an endomorphism field, the ghost integral is pointwise and exact, with no momentum integration
  and no regulator: it contributes the derivative-free local functional int d^4x ln det M(Phi(x)) ... (entering
  the effective action with sign -1) ... and it contributes no kinetic operator"; L3722-3725 "in a zeroth-order
  gauge the internal, Lorentz, and locked-diagonal Faddeev-Popov determinants are pointwise factors, so they do
  not enter the weighted sector sum of Theorem thm:Geff as kinetic operators". It also gives the explicit
  SO(3,1) antisymmetric-gauge determinant det M = (1/64) prod_{i<j}(r_i+r_j) (L3706-3708) and notes the
  diffeomorphism ghost is "a supplied input ... and not a consequence of eq:Smicro" (L3733-3735).
  ch03 eq:Phi-transform (L278-283) confirms Phi -> Omega Phi Lambda (LEFT/fundamental), independently
  corroborating the A-group orbit derivation.
- J10 CONSEQUENCE FOR THE HEADLINE. The statement "the internal FP ghost sector contributes no kinetic
  (d sigma)^2 operator in a zeroth-order gauge" is ESTABLISHED MANUSCRIPT CONTENT, not new here. What IS new:
  (i) the explicit FP operator for the compact-U(4) branch's own condition AWAY from the vacuum,
  M[alpha] = i r alpha + (i/2)(alpha P + P^dag alpha), its spectrum i[r+(h_a+h_b)/2], its determinant
  i^{n^2} prod[r+(h_a+h_b)/2], its invertibility criterion, and its A_mu-blindness; (ii) discharge of bounded
  no-go hypothesis (1) (K=0 fixes the gauge completely, no residual a-gradient freedom); (iii) closure of
  item-229 R6 at the full level; (iv) the normalisation consistency M_mine = i v M_appH reproducing appH's I_16
  at the vacuum (E5a, check against L4834-4836 and L4891-4894).
- J11 grep evidence for the payload decision: "dynamical auxiliary" count 0 in appH (the item-228 H2-relaxed
  class is NOT in the manuscript); "Schur complement" occurs once, appH L5468, in an unrelated cone-geometry
  context. Anchor sentence "Problems~B, C, D and~F remain open." grep count 2 (appH L5098, L5263) - unchanged.
- J12 citation re-pin against live bytes (tree dirty; make_digest --check vacuous): appH L3691 (paragraph head), L3706-3708
  (det M = (1/64) prod(r_i+r_j)), L3712-3715 ("vanishes whenever r_i+r_j=0 ... admissible only on the field-space patch"),
  L3716-3721 ("Because M is an endomorphism field, the ghost integral is pointwise and exact ... contributes no kinetic
  operator"), L3722-3725 ("in a zeroth-order gauge ... do not enter the weighted sector sum of Theorem thm:Geff as kinetic
  operators"), L3734 (diffeomorphism ghost "a supplied input ... and not a consequence"), L4611-4616 (U(4) "not compatible
  with the construction"; "a different compact-symmetry model"), L4628-4629 ("K=0 has a field-independent Jacobian at the
  vacuum"), L4636 ("recorded, not resolved"), L4831 ("Choose the linearized unitary gauge Y/v=0"), L4835-4836 (I_16; w=-2;
  "ultralocal"), L4839-4843 ("A_mu has only an algebraic quadratic term ... not Laplace-type ... not evaluated here"),
  L4891-4893 (finite-cell I_16; J11 had this as L4891-4894 - CORRECTED), L4940-4945 (proper-time limits), L4946-4954
  (recorded LUV^2 mechanism), L4966-4980 (composite metric; "contains no (d sigma)^2" at L4974; -N_0 LUV^2 (d sigma)^2/
  (32 pi^2 v^2) at L4975-4979). ch03 L212-216 (D_mu Phi = partial_mu Phi - i A_mu Phi); ch03 L278-283 (eq:Phi-transform);
  ch08 L34-43 (eq:ch8-sector-sum, label at L35); appH L4838 cites eq:ch8-sector-sum. Proposal cites fixed: L4973-4977 ->
  L4974-4979; L4965-4979 -> L4966-4980; L4891-4892/-4894 -> L4891-4893.
- J12b notation map recorded as R0b: item-228 class writes the internal connection `a_mu`; manuscript and item-229 write
  `A_mu` for the SAME object (ch03 L212-216; appH L4813, L4826-4831). No new field introduced. R0b also records the
  appH L4839-4843 corroboration of the R6 connection-sector finding (cited, not re-proved).
- J13 NUMERIC AUDIT of every number quoted in proposal-r1.md against verify230_r1_output.txt. TEN claims were wrong or
  overstated and were corrected in place: (1) parameter coverage said n in {2,3,4,5} plus n=16 in E5 and lattice N in
  {7,11} - the script has n in {2,3} (A,C,E), {2,3,4} (B), n=4 (E5) and ONE lattice N=11 (line 224); no n=5, no n=16;
  (2) "proper-time/regulator parameters swept" - FALSE, no proper-time integration exists in the script;
  (3) "random matrices from rationals AND normals" - FALSE, complex Gaussians only (default_rng(2301216), scale 3.0;
  E4 uses default_rng(7)); (4) "momenta scanned to |p|=400" - FALSE, the only momentum-like test is plane-wave PHASE
  independence at four phases (0, 0.7, 3.0, 17.0), D3b; (5) group D runs at ONE fixed configuration (n=3, r=2.6,
  ds=0.9) - now recorded as an explicit coverage limit bearing on C12-C14; (6) D1a coefficients quoted as
  c4=2.9e-13, c3=-1.7e-12 - actual c4=-9.59e-14, c3=-1.24e-12; (7) B2a quoted 4e-15 - actual max 1.78e-15;
  (8) C1a quoted 1e-8 - actual 0.00e+00; (9) E5a quoted "<1e-8" - actual 1.03e-08 (passes via atol 1e-8 plus default rtol);
  (10) CTRL-B4c/CTRL-C3c magnitudes quoted 3e1..9e1 - actual 3.288e1..9.402e1. Also corrected: CTRL-C5a construction is
  H=diag(-2r,0,...,0) with the singular pair (a,b)=(0,1) giving r+(h_a+h_b)/2=0 (not "h_0=-2r" alone); CTRL-B6b is the
  a -> a+1e3*a blindness test, not "adding an A_mu-dependence to the gauge condition"; B3a's 1e-10 is a tolerance, not a
  measured deviation; R0b's "residuals <=1e-12" -> c3=-1.2e-12 against a 1e-6 tolerance. Claim table C12/C13/C14
  re-labelled to state the point-check basis. Lesson logged: numbers quoted into prose must be grepped from the output
  file, never recalled.
- J14 proposal-r1.md complete: all 12 required sections in order (Result, Target and status, Source reading, Research and
  reasoning R0-R10 + R0b, Claim classification C1-C20, Proposed changes, Verification scripts, Decisions Taken 1-7,
  Milestone assessment, Status-label recommendation, Author decision needed, Remaining open step, Special instructions).
  PAYLOAD ADJUDICATION: NO PAYLOAD, three independent reasons - (i) the structural conclusion is already established
  manuscript content at appH L3716-3725 and L4836-4843, so a payload would restate it; (ii) the new explicit operator
  belongs to the compact-U(4) branch that appH L4611-4616 marks "not compatible with the construction" and L4636 marks
  "recorded, not resolved", so integrating it without the caveat would misrepresent; (iii) the item-228 H2-relaxed class
  is not in the manuscript (grep "dynamical auxiliary" count 0), so the assembly equality has no manuscript-visible
  right-hand side. A future-payload anchor spec is recorded so the work is not lost. MILESTONE: routine, no trigger
  fires (1: not fired - no manuscript-anchored value for a named missing step; 2: not fired - the ghost sector was never
  a manuscript-kept route, L3722-3725 already excluded it; 3/4/5: not fired). STATUS LABELS: none proposed; critical-path
  set re-derived as A,B,C,D1,E,F,G-derived,N required and H,I,J optional, matching CLAUDE.md rule 1. Problem F stays
  OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. AUTHOR DECISION NEEDED: none.
- J15 final re-run: `python -I verify230_r1.py` exit 0, stdout byte-identical to verify230_r1_output.txt (cmp clean),
  last line "SUMMARY pass=117 fail=0 ctrl=29". No file outside proposals/230-f-fp-measure-ghost-completion/ was created,
  modified, deleted or staged. r1 head frozen.
- J16 SECOND source-reading pass (after the first draft of the proposal) found a passage that CHANGES the ranking in
  R10 and adds independent corroboration to R8: appH L5076-5098, paragraph "What the two preceding results imply for
  Problem~F (conditional; not closure)". Content verified verbatim: (a) L5084-5088 - the structures Problem F needs
  "need an ingredient that ties derivative indices to tangent indices"; the operator eq:O-eta on the emergent background
  "is such an ingredient; it enters as Assumption~\ref{ass:emergent-op}, which is assumed, not derived"; (b) L5092-5095 -
  "the missing step of Problem~F includes discharging Assumption~\ref{ass:emergent-op}, or replacing it by another derived
  ingredient"; (c) L5089-5092 - "The one-loop \Phi--\Phi action of the displayed action on the scaffold contributes to the
  LUV^2 and lnLUV coefficients A and B of eq:Geff-structure only through the curvature of g^(0), not through that of the
  composite metric"; (d) L5077-5088 - in that class neither the displayed action nor its quantum corrections give a
  linearized diffeomorphism invariance, an induced Einstein-Hilbert term, or the Fierz-Pauli block of hypothesis 5 of
  thm:mT. CONSEQUENCES: R10.1 REWRITTEN to separate sub-step (a) (the conditional coefficient -N_0 LUV^2 (d sigma)^2/
  (32 pi^2 v^2), appH L4974-4979, ALREADY in the manuscript, NOT open, must not be re-proposed as a derivation) from
  sub-step (b) (discharging ass:emergent-op, the manuscript's OWN named missing step, GATED on Problem A, and blocked
  inside the present class by L5077-5088). R8 gained an "Independent corroboration from the matter side" paragraph citing
  L5089-5092, with the explicit caveat that it is NOT a proof of the ghost-sector zero. "Remaining open step" item 2
  rewritten accordingly. Source-reading list extended to L5076-5098 and L4925-4980.
- J16b more citation corrections, all re-grepped against live bytes: ch03 eq:Phi-transform display is L279-284 (was cited
  L278-283, three places); ch03 eq:Dmu-Phi display is L214-217 (R0b cited L212-216; claim table C2 now L212-217);
  appH L3698-3700 verified for "a zeroth-order fixing yields a ghost operator that is a field endomorphism rather than a
  differential operator" (cited L3696-3701 range, sentence at 3698-3700); appH L3733-3735 verified for "the
  diffeomorphism ghost is a supplied input of the infrared sector and not a consequence of eq:Smicro"; appH L4611-4616
  verified verbatim for the U(4) incompatibility; ch08 eq:ch8-sector-sum block L34-43 with label at L35 verified; ch17
  L671-676 verified verbatim for the A-gating sentence; appH L4555-4559 and L4565-4572 verified verbatim for the Problem
  F ledger label and Missing step; appH pin 969868f3808857c3351b1ffa0e6d761311bc0b44 / 1,353,883 B RE-CONFIRMED live, as
  were ch03 97f4fd9c.../38,011, ch05 eec25107.../16,243, ch08 0bfbb4c6.../17,305, ch17 76e2d8bf.../39,763, item-229
  proposal-r2 91db75db.../45,657, review-r2 e0bbaddc.../34,108, review-r1 c67cb789.../19,595, item-228 proposal-r2
  0ed33cf8.../35,390, review-r2 082691f5.../20,213, frontier e1f57f40.../3,121,527, ledger 58c7e181.../1,116,770. The
  "Faddeev occurs on 9 lines" grep count was WRONG (10 lines; L4325 omitted) and is corrected. Control-label count
  reconciled: 29 PASS CTRL- lines over 28 unique labels (CTRL-A1a runs twice); CTRL-A1b, CTRL-B2c, CTRL-D1b, CTRL-E3c
  added to the control list, which previously named only 9 of them.
- J17 FINAL STATE. Artifacts (all under proposals/230-f-fp-measure-ghost-completion/): proposal-r1.md 63,879 B sha1
  80490b3f2ada26b5a5761a945d5b7050dae8b5b8, verify230_r1.py 33,139 B sha1 695b95b428de20e3d1ecce4314b284ad11efe6b4,
  verify230_r1_output.txt 11,167 B sha1 177bdf13890405640dc0cde2b4c2cf088ad35628, JOURNAL.md (this file). Verify re-run
  `python -I verify230_r1.py` exit 0, stdout byte-identical (cmp clean), last line "SUMMARY pass=117 fail=0 ctrl=29".
  git status --porcelain: only proposals/230-.../ added by this chain; chapters/appH-microscopic-proofs.tex,
  reports/graph/frontier.yaml and reports/ledger.md were ALREADY modified before this chain started (pre-existing in the
  dispatch snapshot) and were NOT touched. Branch still local/gpu; no git write command run. NO PAYLOAD; no .tex file
  written; no payload_kit/cert chain invoked (nothing to splice). r1 head frozen.
- J18 ORCHESTRATOR IN-PASS SURGERY (post review-r1, 2026-12-16). Gatekeeper review-r1.md (47,561 B sha1
  f79f247c89c70ea4c740d998691bea827ecea9cb) returned ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none |
  FLAGS: none | PROGRESS: first | OPEN: 0/3. The central mathematics, the NO PAYLOAD adjudication and the
  verification pack's substance stand; three MAJOR evidence-record defects (F1 vacuous CTRL-D1b, F2 the
  described CTRL-B6b a->a+10^3*a substitution does not exist in the code, F7 residual false "scanned to
  |p|=400" coverage claim) plus seven MINOR were corrected in place by orchestrator byte surgery per the
  item-226/228/229 precedent. Snippets S1-S9 parsed programmatically from the saved review's fenced blocks;
  11 REPLACE + 1 APPEND applied. proposal-r1.md PRE sha1 80490b3f2ada26b5a5761a945d5b7050dae8b5b8 / 63,879 B
  -> POST sha1 48e4410b792cd517ea8247822e24f92d27dea0cb / 66,979 B (1,022 lines, +3,100 B). PRE bytes
  preserved at scratch/orch230/proposal-r1-PRE-80490b3f.md. S5's quoted PRE had been reflowed by the
  reviewer (a soft line-wrap "E1b (the / orbit leaves" joined to one line); its PRE was re-extracted from
  the proposal's actual bytes (the only difference is that newline), so the replacement is byte-exact. All
  six false/overstated phrases verified absent and all ten corrections verified present. Findings closed:
  F1, F2, F7 (MAJOR) and F3, F4, F6, F8, F9, F10 (MINOR). F5 (script comments) is recorded for the next
  script pass and changes no claim; F1 was closed by the text-only path (option b), so verify230_r1.py and
  its output are UNCHANGED (695b95b4.../33,139 and 177bdf13.../11,167; pass=117 fail=0 ctrl=29). No
  manuscript file touched; no .tex written; no git write command run; branch local/gpu. r1 head (J01-J17)
  remains frozen above.
