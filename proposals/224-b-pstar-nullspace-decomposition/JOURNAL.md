# JOURNAL - item 224, B.nonblock-h2-pstar-nullspace-decomposition-beyond-computed-degrees (round 1)

Researcher round 1. Target: the null-space decomposition beyond the computed degrees -
the NAMED SECOND CONTINUATION of the Problem-B P_* chain (review-223-r1 relaxation 1 L94;
review-222-r1 relaxation 2 L63; ledger ## 223 Open step item (1) L6607-6612; ledger ## 222
Open step item (2) L6519-6521; appH live L2747 bound clause). A structural route to
"rescalings direct-sum closed-gauge" at arbitrary degree, upgrading the item-221 per-degree
statement and completing the P_*-uniqueness description with the item-223 smooth-class
coupling step now proved.

## M1 - source reading (digest + targeted reads)

- Read scratch/digest.md (compact; CURRENT at POST-223; appH marked CHANGED - tree
  permanently dirty, so pins re-hashed from live files, digest freshness not relied on).
- Read IN FULL: appH L2196-2255 (Problem-B ledger entry, Missing step L2225-2234) and
  appH L2685-2804 (recorded forms L2691-2699, P-conditions display L2702-2705,
  P-uniqueness consequence L2706, DtN paragraph L2712-2715, pairing paragraph L2725-2730,
  item-221 paragraph L2732-2741 with bound clause L2736, item-222 paragraph L2742-2751 with
  licensing sentence L2747 (post-replace clause) and bound clause, item-223 paragraph
  L2752-2761 with scoped corollary L2758, Order-LUV^2 anchor L2763).
- Read ch17-agenda.tex L121-137 (Problem B: CRITICAL PATH; OPEN; closure requires
  fixed-volume tensor-block variations from the microscopic action, a specified map
  g^(0)->g, no pre-existing metric) and L671-676 (ass:dictionary gating: "A derivation of B
  or F that still invokes Assumption dictionary is DERIVED only after Problem A is.").
- Read ledger ## 219 (L6314-6352), ## 220 (L6353-6408), ## 221 (L6409-6471), ## 222
  (L6472-6539), ## 223 (L6540-6647): claim/open-step/bounds and the do-not-re-prove lists.
- Read frontier.yaml head edge block (edge_id, gap, src_ranges, why_gating,
  prior_attempts, missing_inputs_named, lead_for_researcher, scan_note, alternates) and the
  post147_decision / counts_note / chain-3 note.
- Read reports/sme-scout-20261215-1733.md: Task 1 Route 3 (graded triangular induction -
  aimed at the clause-(1) gap, CONSUMED by item 222), Route 5 dead end (representation
  theory), Task 2 (smooth class - CONSUMED by item 223; absence of published analysis;
  Seiler formal-geometry caveat: regularity-at-r=0 is analytic, not formal), Task 3/4
  (RP absence; Problem A unchanged). Nothing in the scout speaks to degree-uniform
  null-space decomposition specifically; the decomposition route below is in-core.
- Read proposals/221.../pstar_nullspace.py IN FULL (511 lines: the recorded framework -
  buildA/residualsA Method A, buildB/residualsB Method B, monsA/monsB, nullA/nullB,
  gauge_systemA/null_gaugeA, rescale_prof, dvarpi helpers, N0-N4 + teeth + ghost rider).
- Read proposals/223.../review-r1.md IN FULL (verdict, re-derivations incl. item 5
  decomposition corollary: difference profile (A-beta, C, B3, B4-w*x3) has all dal
  components vanish; adjudication A replace precedent; findings; ranked relaxations).
- Read proposals/222.../review-r1.md relaxations (item 2 = this edge; "would upgrade the
  per-degree uniqueness sentence itself (the proposal's claim-5 upgrade is currently
  conditional)"), proposals/221.../review-r2.md (headline, relaxations).
- Read proposals/223.../payload_src_r1.tex and splice223_r1.py IN FULL (conventions to
  replicate: GuardConfig closer/token_counts/extra_forbidden, manual teeth, escape
  survival, PRE/POST accounting, status count).
- Read MILESTONE.md (triggers 1-5; routine items not milestones).

## M2 - mathematics plan (hand derivation, to be verified)

Framework (recorded, item-220/221): rotation-invariant class, varpi = A(x1 dx2 - x2 dx1) +
C(x1 dx1 + x2 dx2) + B3 dx3 + B4 dx4, A,C,B3,B4 functions of (S=r^2, x3, x4); P_*-system =
81 residuals (1 delta-rho + 16 metric + 64 coupling); Method A = pointwise (S substituted,
plain partials); Method B = recorded formal extraction (S symbolic, Dx, (x1,x2)-monomial
coefficients). Rescale r = (-t2/(2 t1), 0, 0, x3). Recorded dvarpi components (L2697):
dal[0,1] = 2 d_S(S A) (= dw_12), dal[2,3] = d_3 B4 - d_4 B3 (= dw_34), mixed = x1 R3 + x2
d_3 A type with R3 = 2 d_S B3 - d_3 C (reduced conditions R_i of item-222/223).

Planned theorem (arbitrary-degree structural decomposition):
(1) [polynomial, arbitrary d >= 1, arbitrary theta, t1 t2 != 0, Method A pointwise]
    null(P_*-system) = span{r} (+) G_d, G_d = {d varpi = 0 closed-gauge modes of degree
    <= d} = {(0,C,B3,B4): 2 d_S B_beta = d_beta C, d_3 B4 = d_4 B3}; the map
    Phi mod constants -> (2 d_S Phi, d_3 Phi, d_4 Phi) is an isomorphism
    poly_{d+1}(S,x3,x4)/constants -> G_d (Poincare homotopy operator for surjectivity);
    nullity = C(d+4,3) (= 20/35/56 at d=2/3/4 - consistent with the item-221 record);
    every solution has A constant and d varpi constant.
    Route: coupling -> reduced conditions via the item-223 smooth theorem (polynomials are
    smooth+regular: class inclusion, no re-proof); licensed chain clauses (2)-(4) (item-221
    r2 record) + delta-rho -> A constant, w constant (polynomial regularity step);
    difference profile u - lambda r with lambda = w0 is closed-gauge (elementary dal
    computation); conversely r in null (symbolic-theta identity - new check) and
    G_d in null (d varpi = 0 => d Theta = 0 => all residuals zero - new symbolic check);
    direct sum (d varpi(r) != 0).
(2) [smooth-regular class] null = span{r} (+) G_inf (G_inf = smooth closed-gauge modes):
    containment = item-223 corollary record + review-223 item-5 difference re-derivation;
    converse inclusion + trivial intersection elementary; Phi-parametrisation via the
    Poincare homotopy on star-shaped (S,x3,x4)-domains (state the domain hypothesis).
(3) [Method B / formal] MB-null = MA-null at arbitrary degree: containments + item-221 N4
    lift (checked at general d as a control).
Consistency: formula gives 20/35/56 at the record's parameters - the per-degree records
stay records, not restated unconditionally.

New symbolic checks (not re-proofs of 220-223): rescaling satisfies all 81 residuals at
symbolic theta; closed-gauge (Phi-generated) satisfies all 81 at symbolic theta; gauge
parametrisation isomorphism at general d; nullity = C(d+4,3) at d=1..6 by exact rank
computation; null basis structure (u - lambda_u r closed-gauge) at general d; homotopy
operator Psi o H = id, H o Psi = id; teeth everywhere.

## M3 - live pins (re-hashed from live files, 2026-12-15)

- chapters/appH-microscopic-proofs.tex: sha1 1851ca8cbc1c96be79f3a033964c0fc5c5a8a167,
  size 1,347,220 B, 6,759 CRLF lines, 0 bare LF, no BOM. (Matches the ## 223 POST pin.)
- Status exact-sentence count of `Problem~B remains open and PROGRAMME CONDITIONAL.`:
  20 (expect 21 after integration; count the EXACT sentence, not the bare phrase).
- Insertion anchor: the Order-LUV^2 paragraph line. The prefix string
  `locality of the coupling on the replica cover` occurs 3x (L2763, L2791, L2804), but the
  full `\paragraph{Order \(\LUV^2\): ...}` line is unique at L2763. Insertion point: the
  item-224 paragraph is stacked AFTER the item-223 paragraph (L2752-2761) and BEFORE the
  anchor line L2763, i.e. immediately before the Order-LUV^2 paragraph. The splice locates
  the anchor programmatically by the unique \paragraph line, not the 3x prefix.
- chapters/ch17-agenda.tex: sha1 76e2d8bfbb938631eae3295fa3caef30097e6e34, size 39,763 B.
- Coherence-fix candidate clauses (exact live bytes, for the replace_once candidates):
  appH L2747 (item-222 licensing sentence) contains the record-state clause
  "while the constant-relative-rescaling and closed-gauge description of the null space
  remains a statement at the computed degrees of the preceding paragraph;"; appH L2758
  (item-223 scoped corollary) contains "the null-space decomposition of the paragraph on
  the solution space remains a statement at the computed degrees of polynomial profiles, and
  the extraction of the preceding paragraph remains scoped to formal profiles, and neither
  is restated here unconditionally." Both are record-state clauses that would sit false
  directly below the new theorem (item-223 adjudication-A precedent); exact OLD/NEW bytes
  are pinned in the splice script with count==1 asserts and a fallback flag.

## M4 - exploration results (explore_decomposition.py, run captured in explore_run_r1.txt)

Final state: ALL PASS (elapsed ~65 s). explore_decomposition.py sha1 1c259059ce71... (27,219 B);
explore_run_r1.txt sha1 00ebf5357048... (5,725 B). Checks E0-E7 (E4 removed, see below):

- E0 PASS. Closed form nullity = C(d+4,3) = 1 + gauge-dim (gauge-dim = C(d+4,3)-1) reproduces
  the item-221 record 20/35/56 at d=2,3,4 (theta (1,3)) and holds at all five recorded theta
  pairs for d=2,3.  The record stays a record; the formula is checked, not asserted.
- E1 PASS. The constant relative rescaling r = (-t2/(2 t1), 0, 0, x3) satisfies ALL 81
  Method-A residuals identically at SYMBOLIC theta (degree-independent identity).  Four teeth
  (A->A+x3, B4->x3+x3^2, C->x3, B3->x4) each leave a residual nonzero.
- E2 PASS. Every Psi(Phi) for a monomial gauge parameter Phi of degree <= deg+1 (deg=1,2,3;
  10/20/35 monomials) satisfies all 81 residuals at symbolic theta; linearity lifts to general
  Phi.  Three non-gauge teeth (A=x3, C=x3, B4=x3) each fail.
- E3 PASS. On general smooth gauge-parameter profiles (Method B, Function jets, symbolic
  theta): all dal components of d varpi vanish by commuting partials, delta-Theta = 0 and all
  81 residuals simplify to zero.  Teeth: A = d_S Phi2 (not closed gauge) leaves a nonzero dal.
- E4 REMOVED - BOUNDED NEGATIVE on a non-load-bearing supporting sub-claim.  The reduced-set
  claim "the 16 metric residuals are automatic once R1=R2=R3=R4=0" was explored and found
  FALSE: on correctly-constructed reduced-set profiles (A(S) + Psi(Phi) + w0 x3, S substituted
  pointwise) 8 of the 16 metric residuals are generically nonzero.  A symbolic Method-B
  computation gives dG = 2 diag(t1^3 w12, t1^3 w12, t2^3 w34, t2^3 w34) with all off-diagonals
  zero on the reduced set, but that diagonal formal structure does NOT force the pointwise
  sigma-reflected metric residuals to vanish.  E4 is NOT load-bearing: the theorem is verified
  directly by E5 (full 81-residual null space) and uses no reduced-set metric-automaticity.
  Recorded honestly; it does not touch the theorem.  (Two earlier draft teeth in E1 and a dead
  if-False-else in E2 were also bugs found and fixed; see Decisions in proposal-r1.)
- E5 PASS. For d=1..5 at theta (1,3) (and d=1..3 at theta (5/2,1/7)): null space has nullity
  C(d+4,3) = 1 + gauge-dim (10/20/35/56/84 at d=1..5); every null vector u decomposes as
  u = lambda_u r + (closed-gauge) with lambda_u = -2 t1 A_u/t2 and A_u constant; r is a
  solution and is not gauge, so the sum is direct.  Runtime ~0.2/0.5/1.9/6.2/21.2 s.
- E6 PASS (after a rank-vs-nullity fix). Psi: poly_{d+1}/constants -> G_d, Phi -> (2 d_S Phi,
  d_3 Phi, d_4 Phi), is an isomorphism at d=1,2,3: rank(Psi on monomials) = 9/19/34 =
  C(d+4,3)-1 = gauge-dim (nullity of the gauge system), with the Poincare homotopy operator H
  as a two-sided inverse mod constants (H Psi = id mod const, Psi H = id) on random tests.
  FIX: the first draft compared rank(Psi) to grank (the gauge-system matrix RANK, 7/21/46)
  instead of the gauge DIMENSION = nullity len(gbasis) = 9/19/34; corrected.
- E7 PASS. (a) Lift control (extension of the item-221 N4 record to d=3,4): the Method-B
  residual with S := x1^2+x2^2 equals the Method-A residual component-by-component for random
  profiles at two theta pairs.  (b/c) The Method-B null space at d=2,3 has nullity C(d+4,3),
  and the rescaling, the C=1 gauge mode and every monomial-Psi gauge profile satisfy the MB
  residuals at symbolic theta (MB-null = MA-null between the containments).

Summary: the arbitrary-degree decomposition null = span{r} (+) G_d, nullity C(d+4,3), is
verified structurally (E1/E2/E3 converses + E5 forward structure + E6 parametrisation) and is
consistent with the item-221 per-degree record (E0).  The only negative is the non-load-bearing
E4 reduced-set metric-automaticity sub-claim, recorded as a bounded negative.

## M5 - verification pack (verify_decomposition.py, run captured in verify_run_r1.txt)

verify_decomposition.py sha1 237287029bf8... (17,357 B); verify_run_r1.txt sha1 (see below).
Formal numbered pack V1-V7, each with a POSITIVE CONTROL that fires; final line ALL PASS
(exit 0, exact sympy, no CLI args).  A V7a sign bug (hand-reconstructed profile negated grp(0))
was found and fixed by adding a profGroupsB helper before the first run.

- V1 PASS. r = (-t2/(2 t1),0,0,x3) satisfies all 81 residuals identically in theta.  Control:
  B4 -> x3 + x3^2 leaves a residual nonzero (check has teeth).
- V2 PASS. All 65 monomial Psi(Phi) (degree <= 4) satisfy all 81 residuals at symbolic theta.
  Control: C = x3 (non-gauge) leaves a residual nonzero.
- V3 PASS. General smooth gauge-parameter profiles (Method B, Function jets): all dal of d varpi
  vanish, delta-Theta = 0, all 81 residuals simplify to zero.  Control: A = d_S Phi2 (non-closed)
  leaves a nonzero dal component.
- V4 PASS. d=1..4 at theta (1,3): nullity = C(d+4,3) = 1 + gauge-dim (10/20/35/56) and every null
  vector decomposes as lambda r + closed-gauge with A constant.  Control: A = x3 fails membership.
- V5 PASS. Psi is an isomorphism poly_{d+1}/constants -> G_d at d=1,2,3 (rank = gauge-dim =
  C(d+4,3)-1 = 9/19/34) with the Poincare homotopy a two-sided inverse mod constants.  Control:
  rank vs C(d+4,3) without the -1 fails.
- V6 PASS. C(d+4,3) reproduces the recorded nullities 20/35/56 at d=2/3/4.  Control: off-by-one
  target 21/36/57 fails.
- V7 PASS. (a) Method-B residual with S substituted == Method-A residual for random profiles at
  d=3,4, two theta pairs (lift control).  (b) Method-B null space at d=2,3 has nullity C(d+4,3).
  Control: MB residual of p vs MA residual of a different profile q mismatches.

The controls are fault injections proving each predicate is not vacuously true.  No sp.Poly(0)
monoms() trap and no final sp.collect diagnostic is used (exact expand/==0 tests only).

## M6 - payload + splice (splice224_r1.py, output captured in splice_run_r1.txt)

payload_src_r1.tex sha1 0b0a4a95f0d6... (3,162 B source; 3,174 B CRLF-normalised INS, 10 CRLF).
splice224_r1.py sha1 1e7a5bcd0121... (8,006 B).  appH-spliced-r1.tex sha1 8f6feae6c77a...
(1,350,355 B).  splice_run_r1.txt sha1 c3fe2729c888... (1,355 B).

Three edits, all byte-accounted and asserted:
- (1) INSERT-ONLY payload before the unique Order-LUV^2 anchor (appH L2763 PRE / L2773 POST),
  i.e. after the item-223 paragraph.  Payload POST lines 2763-2772 (9 content lines + trailing
  blank).  This is the main deliverable.
- (2) replace_once coherence fix, item-222 clause (appH L2747 PRE): OLD_A "the constant-
  relative-rescaling and closed-gauge description of the null space remains a statement at the
  computed degrees of the preceding paragraph" -> NEW_A "... is established at arbitrary degree
  below".  OLD_A count 1 -> 0, NEW_A count 1.  Delta -30 B.
- (3) replace_once coherence fix, item-223 clause (appH L2758 PRE): OLD_B "the null-space
  decomposition of the paragraph on the solution space remains a statement at the computed
  degrees of polynomial profiles" -> NEW_B "... is established at arbitrary degree in the
  paragraph below".  OLD_B count 1 -> 0, NEW_B count 1.  Delta -9 B.
  FALLBACK: if the gatekeeper rejects (2) or (3), edit (1) stands alone and that clause is
  flagged stale in the proposal (item-223 adjudication-A precedent).  (2)/(3) lie above the
  anchor and are independent of (1).

Guards: payload guards CLEAN.  27 positive controls all FIRE: 23 kit controls (11 base +
non-ascii + start + closer + closer-count + closure-claim + process-language + new-label +
escape-tail + inline-split + double-backslash-cmd + orphan-name + token-count:first; the cite
control is skipped because cite_keys=None) + 2 manual token teeth (token pins 2..3: "with the
regularity hypothesis", "not restated here as new facts") + 2 manual overclaim teeth
("overclaim-without-regularity", "overclaim-arbitrary-profiles").  EXACT control count recorded
(stale-count bug class): 23 kit / 27 total.

Byte accounting: POST = PRE 1,347,220 + INS 3,174 + (-30) + (-9) = 1,350,355 B (asserted).
Status exact-sentence count PRE 20 -> POST 21 (asserted).  No BOM, no bare LF, anchor and payload
each occur once, NEW_A/NEW_B each once.  escape_survival(payload,payload) = {} (direct-authored
payload; the escape guards in check_payload are the real protection).

Insertion-point sanity (spliced file): item-223 paragraph ends L2761, blank L2762, payload
L2763-2771, blank L2772, Order-LUV^2 anchor L2773.  Structure matches the item-221/222/223
\paragraph blocks (title line + consecutive body lines, blank-line separated).

## M7 - out-of-repo compile certificate (cert224_r1.py, output in cert_run_r1.txt)

cert224_r1.py sha1 1ef28fcff2e4705bcf0b1ec5da90786492a54f2f (5,028 B).  cert_run_r1.txt
sha1 69f43a8914a723c433fa407bcb39c6b317f70a17 (2,219 B).  Scratch build tree C:/Users/redgi/cert224r1
(never inside the repository); the certificate removes its build sub-trees and reports
`scratch trees removed: True`.

FIRST RUN - FAIL, both causes were probe defects, not manuscript defects:
(a) ABSENT probe `for arbitrary profiles` returned 2 in the spliced bytes.  Both hits are
PRE-EXISTING unrelated text (bytes 767499 / 767657, rotated-frame/bundle passage "only a constant
chi solves the equation (exact, for arbitrary profiles)").  The probe was a bad guard, not a
payload problem: the overclaim it aimed at (claiming the decomposition for arbitrary profiles)
is already guarded at payload level by the `overclaim-arbitrary-profiles` forbidden regex whose
teeth FIRE in the splice run.  Probe dropped, reason recorded in the cert script comment.
(b) NEW probe `the rescaling part one-dimensional and degree-independent` returned 0 in the PDF
while present in the spliced bytes: a pre-existing hyphenated word elsewhere on the line is
de-hyphenated by pdftotext across a line break, and the kit's flattening
`re.sub(r'\s+',' ',re.sub(r'-\s*\n\s*','',txt))` then joins it into a different token stream.
Fixed by replacing it with three hyphen-free probes verified to occur exactly once in the spliced
bytes (NEW list is now 10 probes).

SECOND RUN - CERT224R1 PASS.  Invariant outputs, verbatim from cert_run_r1.txt:
- spliced file pinned: 8f6feae6c77acb2ebdfa970947228a8ddd6ab2a4
  chapters/appH-microscopic-proofs.tex (1350355 B) - matches the splice POST exactly.
- sequence pdflatex; bibtex; pdflatex; pdflatex, rc=[0, 0, 0, 0].
- undefined citations 0, undefined references 0, multiply defined 0, "There were undefined" 0.
- bibtex Warning-- 0.
- Overfull hbox: total 0, > 2.0pt 0, max 0.000pt.  Right-margin discipline satisfied (directive
  2026-11-26 / item 130 threshold): the payload adds no overfull box at all, so no scan entry
  beyond the threshold can be attributed to it.
- Output written: 575 pages, 4097524 bytes.
- all 10 NEW probes = 1 in the PDF text: title fragment, "at arbitrary polynomial degree",
  "The converse inclusions are elementary", "the two families meet only at zero",
  "parametrised by the gauge potential modulo constants", "homotopy operator on the star-shaped
  chart domain", "not restated here as new facts", "There is a smooth analogue", and both
  coherence-fix clauses ("is established at arbitrary degree below" / "... in the paragraph
  below").  The last two are the only PDF-level evidence that edits (2)/(3) landed.
- throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines; trailing-space control
  rc=2 -> FIRED.
- 3 present-controls (item-223 text: "the extension of the coupling step beyond these polynomial
  profiles is not established here", "sign-reversed on mixed components", "remains scoped to
  formal profiles") all = 1: the certificate's spliced tree really contains the surrounding
  recorded material, so a 0-count elsewhere is meaningful.
- 6 absent-probes = 0 in the PDF and 0 in the spliced bytes, each with an injected
  positive control that FIRES (injection-teeth True): "the researcher", "this package",
  "Problem~B is now solved", "is now derived", "holds for arbitrary smooth profiles",
  "without the regularity hypothesis".

Certificate scope limit (recorded, not asserted in the proposal beyond this): pdflatex compiling
the spliced file proves the payload is well-formed TeX, introduces no undefined or multiply
defined reference (in particular `ass:EE` and `ass:dictionary` resolve), and breaches no
right-margin threshold.  It does not verify any mathematics; the mathematics is carried by
explore_decomposition.py and verify_decomposition.py (M4/M5).

## M8 - within-round revision: the two coherence clauses extended and re-certified

Found while drafting proposal-r1.md by reading the two live sentences in FULL (not the clipped
clauses logged in M3).  Two defects in my own first-generation edits (2)/(3):

1. appH L2758 ends "... and the extraction of the preceding paragraph remains scoped to formal
   profiles, and neither is restated here unconditionally."  First-generation NEW_B replaced only
   the FIRST coordinate of that three-part tail, leaving "neither" with an antecedent set whose
   meaning had changed - so the POST sentence could be misread as item-223 DENYING the
   decomposition.  Fixed by extending OLD_B over the whole 262 B coordinated tail and rewriting it
   grammatically, keeping the surviving formal-profile scoping (which is a certificate
   present-control) and dropping "neither".
2. Both first-generation NEW clauses said "at arbitrary degree", eliding the d>=1 hypothesis that
   the payload states precisely ("for every \(d\ge1\)").  Both now carry "\(d\ge1\)".

The payload is UNCHANGED: INS sha1 ea05eb5b17ed973543144718e620581525860476 / 3,174 B, identical to
M6, so the main deliverable is byte-for-byte what was first certified.  Only the two cross-reference
clauses moved.

Supersession bytes preserved before editing in place (memory: pinned-file supersession):
  splice224_r1_prev.py  1e7a5bcd0121e42acb27f4388ee53129e22fcfda  8,006 B  (first generation)
  cert224_r1_prev.py    1ef28fcff2e4705bcf0b1ec5da90786492a54f2f  5,028 B  (first generation)
  splice224_r1.py       4501281fd21bc3b2638682dd3e1bd56367342127  9,087 B  (current)
  cert224_r1.py         466056a7288fc7506bbe49bd0695a467b267ed17  5,257 B  (current)

Re-run results:
- splice: payload guards CLEAN; 27 controls fire (23 kit + 2 token + 2 overclaim); PRE unchanged
  1851ca8c.../1,347,220 B; INS unchanged; POST db4e009fe9b37e8a6cd9fd5ca269fe542d94dbf5 /
  1,350,366 B (= 1,347,220 + 3,174 - 23 - 5, asserted); deltas OLD_A->NEW_A -23 B, OLD_B->NEW_B
  -5 B (were -30 / -9); anchor PRE 2763 -> POST 2773; payload POST lines 2763-2772; status 20->21;
  no bare LF, no BOM; SPlice224_r1 OK.  splice_run_r1.txt regenerated:
  1c2729d5ba8b7248b7c7edc7b04fc2619be36ff8 / 1,355 B.
- POST content verified: both NEW clauses once, both stale "remains a statement at the computed
  degrees" clauses zero, "and neither is restated here unconditionally" zero, "remains scoped to
  formal profiles" once (control survives), item-221 L2735 "holds within this polynomial class at
  the computed degrees" untouched once.
- cert (scratch C:/Users/redgi/cert224r1, outside the repo): CERT224R1 PASS.  rc=[0,0,0,0];
  undefined citations 0 / references 0 / multiply defined 0; bibtex Warning-- 0; Overfull hbox
  total 0, >2.0pt 0, max 0.000pt; 575 pages, 4,097,590 bytes; all 10 NEW probes = 1 (the two
  coherence probes are now hyphen-free and stop before the inline math: "description of the null
  space is established for every degree", "decomposition of the paragraph on the solution space is
  established for every degree"); git diff --check rc=0 with the trailing-space control FIRED;
  3 present-controls = 1; 6 absent-probes = 0 in PDF and in bytes with injection-teeth True;
  scratch trees removed True.  cert_run_r1.txt regenerated:
  98382f5d8e95e882d9d2b375bb92fdc1c12db071 / 2,267 B.

Also checked while drafting: grep over chapters/ for "computed degrees|arbitrary degree|remains a
statement" returns exactly L2735, L2747, L2758.  L2747/L2758 are limitation DISCLAIMERS falsified by
the new paragraph -> edited.  L2735 (item-221) is a SCOPED TRUE statement of a proved result, not a
disclaimer -> flagged in the proposal, deliberately NOT edited (minimal-text rule).  No other stale
passage exists in chapters/.

proposal-r1.md written: 728ff309c79e6713d4148f1b13fe469542037944 / 36,503 B (LF, no BOM).

## ROUND 2 - stage-1 review revision (2026-12-15)

Review addressed: proposals/224.../review-r1.md (a334d1ac..., 8,213 B) - ACCEPT WITH REQUIRED
REVISIONS, 0 blocking / 2 major.  Journals read in full: scratch/gk224-scan/stage1.md (80d4439a...,
20,843 B), passA.md (881954b1..., 29,769 B), gk-e4probe-r1.py + out.  Verdict direction: core
decomposition valid and independently re-derived; required revisions F1 (E4 record), F2 (payload
attribution), F3 (cert offsets); RESEARCHER-DECISION on F2 variant + Q1 wording.

### R2-M1 - F2 payload correction (variant A chosen)

RESEARCHER-DECISION: variant A over variant B.  Variant A scopes the solution-space paragraph to the
d=2,3 direct-sum STRUCTURE and attributes 20/35/56 at d=2,3,4 to arithmetic evaluation of the derived
formula ("arithmetic consequences of the formula"), removing any implication the paragraph records
them; variant B is correct but leaves the attribution implicit.  A self-drafted "consistent with the
recorded values" option was REJECTED (the manuscript paragraph does not record the values -> would
reintroduce the false attribution).  payload_src_r2.tex: line 5 final sentence replaced, +76 B;
lines 1-4,6-9 byte-identical to r1.  Payload source 506b42799630ccea37d32616e5f4db4c03947d4a /
3,238 B (LF, 8 LF).  Token "not restated here as new facts" count 1.  INS (CRLF) 3,250 B
sha1 7ab755daa4c4423c3a144d6d62144523553f33a7, CRLF=10.  check_payload CLEAN, 23 kit controls fire.

### R2-M2 - F1 E4 reconstruction (option (a): new r2 script)

RESEARCHER-DECISION: reconstruct the E4 probe as explore_decomposition_r2.py (option a) rather than
drop-and-cite-only-gatekeeper (option b) - produces own corrected derivation-grade evidence and
converts a false negative into a positive supporting lemma.  CORRECTED FACT: within the recorded
framework class the 16 metric residuals ARE automatic on the reduced set R1..R4=0 (the round-1
"bounded negative: 8 of 16 generically nonzero" is FALSE as recorded; the r1 E4 code was deleted,
cause not identifiable, comment block internally inconsistent).  Structural reason: on the reduced
set the mixed dvarpi components vanish by the chain-rule identities, dTh block-diagonal, dG diagonal
with sigma-invariant entries -> all 16 metric residuals zero.  explore_decomposition_r2.py
0bca9aa6c0af4119cfd09a05e20672c7d5494486 / 11,034 B; explore_run_r2.txt 4d38c17be5bec02e0b3d2204ee3
5ac93303c718b / 3,843 B.  EXPLORE-R2 ALL PASS: P1 12/12 trials all-16-zero (symbolic+rational
theta), P2 teeth 4+4 nonzero, P3 4/4 mixed-dal x 6 trials, P4 4/4 dG diagonal, P5 r-profile 0
nonzero.  Corroborated by gatekeeper gk-e4probe-r1.py (GK-E4PROBE OK).  Correction recorded in
proposal ONLY; NOT propagated to ledger/frontier (orchestrator writes those later).  Non-load-bearing
for the theorem (E5/V4 full 81-residual null space).

### R2-M3 - F3 cert offsets refreshed

The first-gen offsets 767499/767657 were cited in proposal-r1.md decision 6 + JOURNAL M7 (comment
ABOUT the cert probe), NOT literally in cert224_r1.py.  r2-POST offsets recomputed: 767586/767744
(exactly +76 = payload delta).  Shift history 767499/767657 -> 767510/767668 (r1 in-round delta,
+11) -> 767586/767744 (r2 payload correction, +76).  Count-2 justification unaffected; both hits are
pre-existing rotated-frame/bundle text.  Recorded in cert224_r2.py NOTE comment.

### R2-M4 - Q1 wording

"extrapolated to all d>=1" -> "degree-uniform structural derivation, confirmed per degree at
d=1..5" throughout proposal-r2.md.  Payload has no such wording (says "extends to arbitrary degree"
/ "for every d>=1") -> payload unchanged by Q1; only F2 changes it.  No GuardConfig token / cert
probe affected.

### R2-M5 - splice r2 (byte-safe surgery)

splice224_r2.py derived from r1 by _mk_splice_r2.py (15f11a93..., 3,150 B): r1 pin asserted before
edit, OLD_A/NEW_A/OLD_B/NEW_B/ANCHOR/STATUS literals verified byte-preserved after.  Edits (2)/(3),
guards, pins, manual teeth unchanged (Q2).  splice224_r2.py beb72b7691c8ba46328d06a6c782ea41b3bdc882
/ 9,950 B.  Run: payload guards CLEAN, 27 controls fire (23 kit + 2 token + 2 overclaim);
PRE 1851ca8c.../1,347,220 B; INS 7ab755da.../3,250 B CRLF=10; POST 399491ff1d5146b75bad75c7aef67fe
abc5fa4d8 / 1,350,442 B; deltas -23/-5; anchor PRE 2763 -> POST 2773; payload POST lines 2763-2772;
PRE CRLF 6759 bare-LF 0 BOM False; POST CRLF 6769 bare-LF 0; status 20 -> 21; byte accounting
1,350,442 = 1,347,220 + 3,250 - 23 - 5; SPlice224_r2 OK.  splice_run_r2.txt 8aa75c33..., 1,535 B.
Independent reconstruction (PRE + payload insert + 2 clause replaces) BYTE-IDENTICAL to
appH-spliced-r2.tex; corrected variant-A sentence x1, false-attribution fragment x0, NEW_A/NEW_B x1,
OLD_A/OLD_B x0, payload x1, anchor x1.  appH-spliced-r2.tex 399491ff.../1,350,442 B.

### R2-M6 - cert r2 (fresh out-of-repo dir)

cert224_r2.py derived from r1 by _mk_cert_r2.py (f847c82e..., 3,037 B): POST pin -> r2, tag ->
cert224r2, CERT224R2, F3 NOTE offsets refreshed.  cert224_r2.py 67bd48ac6a96ea857c60e651c8df99ffe10
f53f8 / 5,649 B.  Probes pre-verified in r2 POST bytes: 10/10 NEW x1, 3/3 CTRL x1, 6/6 ABSENT x0.
Run into C:/Users/redgi/cert224r2 (fresh, outside repo): CERT224R2 PASS.  rc=[0,0,0,0]; undefined
citations 0 / references 0 / multiply defined 0; bibtex Warning-- 0; Overfull hbox total 0, >2.0pt 0,
max 0.000pt; 575 pages, 4,097,852 bytes; 10/10 NEW probes x1; 3/3 present-controls x1; 6/6
absent-probes x0 with injection-teeth True; git diff --check rc=0 with trailing-space control FIRED
(rc=2); scratch trees removed True.  cert_run_r2.txt da8718dc..., 2,267 B.

### R2-M7 - r1 artifact retention (Q5 RETAIN) verified

All r1 artifacts re-hashed and confirmed byte-identical to the stage-1 pins (see proposal-r2.md
"Round-1 to round-2 change list").  verify_decomposition.py re-run on the current tree: ALL PASS.

### R2-M8 - proposal-r2.md written

proposal-r2.md written (all sections; Decisions Taken for F2 variant + F1 option + Q1; corrected E4
bounded statement; reproduction pack with EXACT r2 counts; round-1 -> round-2 change list).  No file
outside proposals/224.../ touched; no git write command run; no status/priority/completion label
changed; Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; Missing step untouched.

## ROUND 3 - final-verdict review revision (2026-12-16)

Researcher round 3.  Target: the SINGLE required revision from the final-verdict gatekeeper review
`review-r2.md` (sha1 1e0d6555d98ce732d1bd76a80312c09304e87380, 14,513 B): "ACCEPT WITH REQUIRED
REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: improving | OPEN: 0/1".  The core
decomposition, all round-1/2 corrections (F1/F2/F3/Q1), the reconstruction, the certificate and the
scan-union discharge are CLOSED AND GREEN and are NOT reopened or reworked.  Problem B stays OPEN /
CRITICAL PATH / PROGRAMME CONDITIONAL; Missing step untouched; RDM reading inherits input (I); no
re-proof or contradiction of the item-220/221/222/223 records; no new \label or \cite; LINEAR framing.

### R3-M1 - wording decision + the sole payload clause fix

RESEARCHER-DECISION (wording): the review's primary NEW is adopted.  payload_src_r3.tex line-4 clause

    OLD: satisfies all \(81\) residuals identically in \(\theta\)
    NEW: satisfies every residual of the \(P_\ast\) system identically in \(\theta\)

chosen over the two permitted equally-accurate alternatives "all residuals of the \(P_\ast\) system" /
"the full \(P_\ast\) system" (the primary is the B1-judged smallest accurate record).  Hard rules
honoured: NO unanchored count reintroduced (the number 81 is removed entirely); the 1+16+64
decomposition is NOT spelled out in the payload (would exceed the minimal-text rule).  Grammar verified:
"...and every closed-gauge mode satisfies them..." now has "them" = "every residual of the \(P_\ast\)
system".  No new physics, no new assumptions, no scope change (r satisfies the full unreduced system,
hence the recorded conjunction).  Applied by _mk_payload_r3.py (b758bbf5d598c38de87f819dbf1ab79f6fb05185,
2,812 B; byte surgery; r2 pin 506b4279... asserted; OLD count 1; result verified to differ from r2 by
exactly that one replacement; lines 1-3 and 5-9 byte-identical; only line 4 changed; "81" absent from
the r3 payload).  payload_src_r3.tex 144a433916de4813fd062b3354aea747f5a3a1f4 / 3,257 B (LF, 8 LF).
INS (CRLF) 4d7206d308eabbd65ebc3ae5781c79deb404cfb0 / 3,269 B, CRLF=10 (line count unchanged vs r2;
+19 B = clause delta, 56 B -> 75 B).  GuardConfig re-checked against the corrected payload: the three
token pins still 1 (none lies in the changed clause), both overclaim guards still fire, and 27 controls
fire (23 kit + 2 token + 2 overclaim) - unchanged from r2, so no stale-count issue.

### R3-M2 - splice r3 (byte-safe surgery)

splice224_r3.py derived from r2 by _mk_splice_r3.py (a50c37cce777fe626126b3e9008d948fcb2d9f94, 3,534 B):
r2 pin beb72b76... asserted before edit; OLD_A/NEW_A/OLD_B/NEW_B/ANCHOR_PREFIX/STATUS literals and the
whole GuardConfig verified byte-preserved after (edits (2)/(3) byte-identical to r2, closed under Q2).
splice224_r3.py 49a30dcb0b09e0717dfdb403cb61d5ffb9cc8166 / 10,059 B.  Run: payload guards CLEAN, 27
controls fire; PRE 1851ca8c.../1,347,220 B; INS 4d7206d3.../3,269 B CRLF=10; POST
d39752ea2e28b887f800e1f73129dc4c80562bcf / 1,350,461 B; deltas -23/-5; anchor PRE 2763 -> POST 2773;
payload POST lines 2763-2772 (10 CRLF, line count unchanged); PRE CRLF 6759 bare-LF 0 BOM False; POST
CRLF 6769 bare-LF 0; status 20 -> 21; byte accounting 1,350,461 = 1,347,220 + 3,269 - 23 - 5 (CLOSED);
SPlice224_r3 OK.  splice_run_r3.txt 1c8848490794b04bc6ce1bdc1240744ba7cf2955 / 1,535 B.
appH-spliced-r3.tex d39752ea... / 1,350,461 B.  Corrected clause present x1; the old "all \(81\)
residuals" and any "(81)" absent x0; the anchor was matched on the FULL unique line (count 1), never the
prefix (prefix count 3).

### R3-M3 - cert r3 (fresh out-of-repo dir)

cert224_r3.py derived from r2 by _mk_cert_r3.py (e6a6cef29f0c125ecadda7620743004acd1604e2, 5,063 B;
backslash and newline built from integer byte lists, immune to escape-eating): POST pin -> r3, tag ->
cert224r3, CERT224R3, F3 NOTE offsets refreshed to r3 (767605/767763; the +19 shift is recorded in the
history), PLUS the two probe-set updates the clause fix requires: one NEW present-probe "satisfies every
residual of the" (the r2 NEW set never probed the changed clause, so this verifies the fix landed,
exactly once) and one ABSENT probe r'all \(81\) residuals' (the old unanchored-count clause; bytes-level
injection teeth).  Probe LOGIC, present-controls and the git-diff control unchanged.  cert224_r3.py
83d0d25bdc36ce8d4821c13c46a6778b58100747 / 5,960 B.  Probe shape 11 NEW / 3 CTRL / 7 ABSENT.  Run into
C:/Users/redgi/cert224r3 (fresh, outside repo): CERT224R3 PASS.  rc=[0,0,0,0]; undefined citations 0 /
references 0 / multiply defined 0; bibtex Warning-- 0; Overfull hbox total 0, >2.0pt 0, max 0.000pt; 575
pages, 4,097,847 bytes; 11/11 NEW probes x1 (incl. "satisfies every residual of the": 1); 3/3
present-controls x1; 7/7 absent-probes x0 with injection-teeth True (incl. "all \(81\) residuals": 0);
git diff --check rc=0 with trailing-space control FIRED (rc=2); scratch trees removed True.
cert_run_r3.txt e06be5b5c6356914d3a1bce85a69944342f39062 / 2,443 B.

### R3-M4 - r1/r2 artifact retention verified

All 26 frozen r1/r2 artifacts (including the *_prev.py files and every *_r1.txt / *_r2.txt) were
re-hashed and confirmed byte-identical to the round-3 baseline; no r1/r2 file was overwritten or
deleted.  The only JOURNAL.md change this round is the round-3 append (this section).

### R3-M5 - proposal-r3.md written

proposal-r3.md written (all sections; Decisions Taken for the wording choice; corrected-snippet record
with the OLD/NEW bytes verbatim; reproduction pack with EXACT r3 pins/counts; round-2 -> round-3 change
list = the one payload clause + downstream pins + the two required cert-probe updates, with the F3 NOTE
offset refresh recorded as a comment-only downstream consequence).  proposal-r3.md
146a7027937f3a6aefc94d5c3893c0af88140ce9 / 26,520 B.  No file outside proposals/224.../ touched; no git
write command run; no status/priority/completion label changed; Problem B stays OPEN / CRITICAL PATH /
PROGRAMME CONDITIONAL; Missing step untouched; LINEAR framing; spacetime emergent.
