# Proposal 132-d-ghost-vector-block, round 2

Round 2 of the ACCEPT WITH REQUIRED REVISIONS verdict on round 1
(`review-r1.md`, findings F1-F5; math journal `out-gk132-math-journal.txt`
J1-J27). This file is standalone: r1 remains on disk unmodified; all r2
artifacts carry the `-r2` suffix. Every blocking and major finding is
addressed below (F1 sign fix, F2 summation-convention pin, F3 re-pins and
typed defect terms, F4 alpha-epsilon test-scope closure), plus the mandatory
re-runs: both verifiers GREEN on revised bytes with journaled outputs, all
generator guards shipped with injected positive controls that fired, and a
fresh spliced-compile certificate on the FINAL payload bytes.

## Result

1. **F1 (blocking) - corrected identity established three ways.** For the
   unweighted abstract-label trace of the lowered frame components,
   U_xa := sum_b R_bxba, the identity is
   U_xa = Ric_xa + 2 sum_{b: eta_bb=-1} R_bxba (NOT minus 2): frame-free
   algebra over generic components (script A, check A2, all 16 (x,a)),
   per-frame on all four geometric frames for all (x,a) (script B, check
   B1r2.diagnostic-identity-all-xa), and the wrong-sign "-2" variant is
   rejected by controls that demonstrably fired (A2.minus2-sign-rejected,
   B1r2.minus2-identity-rejected). The r1 recorded FLRW row values satisfy
   the +2 identity (J4, J13).
2. **F2 (blocking) - summation convention re-derived and pinned; the two
   accepted passages reconcile; no prior-claim error.** Read with standard
   Einstein summation, the raised pair R_ab{}^{cd} being the eta-eta raise of
   the lowered frame components, the re-entry of the S branch into the D
   component of the class double bracket sum_a eta^{aa}[D_a,[D_a,D_x]] is
   the mixed Ricci tensor with the sign s_R at which the class array is
   taken relative to the eq:riemann components: coefficient =
   s_R Ric_x{}^e (check B1r2.std-reentry-is-mixed-Ricci-all-frames-all-xa,
   all four frames, both signs, both pair orderings, ALL (x,a)). Under this
   pin the L1630 identification R_ab{}^{ae} = -Ric_b{}^e is the s_R = -1
   reading (consistent by construction), and the finite-N record
   R_ab{}^{ae}D_e = 12 D_b at L1742 is reproduced by the same eta-weighted
   reading (A7: weighted Clifford double bracket is uniformly 12 gamma_b,
   while the unweighted sum is non-uniform, mixvals [12,4,4,4] - the
   recorded uniform 12 pins the weighted convention). The r1 payload gloss
   "printed (unweighted)" is withdrawn; the unweighted lowered trace U is
   retained only as a named algebraic diagnostic, and the Lorentzian
   "neither +Ric nor -Ric" negative-evidence clause is deleted from the
   payload. No edit to L1626-1630 or L1742 is proposed and no
   PRIOR-CLAIM-ERROR referral is filed (decision and reasons below).
3. **Bounded non-realisation (iii) survives and is strengthened.** On the
   module A.D over the two-sphere, flat-sliced FLRW A(t), Schwarzschild and
   Kasner, for every sign assignment of T and R and both pair orderings:
   the principal symbol of the ghost block agrees with the supplied
   M = g^{ab} nabla_a nabla_b xi + R^mu_nu xi^nu (B2r2, 32 cells), and the
   full operator never equals M for either Q-M or Q+M (B3r2, NONE on all
   four frames). The t_a-repaired model (F4 delta) leaves the symbol
   untouched and both defects non-zero across the widened sweep of all
   4 frames x 8 assignments x 2 tflags (B5r2), with t_a entering only the
   identity component of the commutator (A3, with a fired contamination
   control).
4. **F3 (major) - counts and coefficients re-pinned under the class-standard
   convention; defect content typed.** The monomial counts are invariant
   under the storage convention (S2: 15/18, FRW: 75/90 for both s_R
   readings, B4r2.counts records). The FLRW zero-order A0 coefficient is a
   convention output, now pinned: s_R = -1 (the L1630 identification sign)
   gives -6A''/A - 3(A')^2/A^2 (the r1 recorded value, J19), while s_R = +1
   gives -3(A')^2/A^2 (check B4r2.FRW-zeroth-repin asserts both). Typed
   probes decompose the zero-order defect: curvature/anholonomy-only
   (sT = 0) keeps -3(A')^2/A^2; torsion-only (curvature array off) keeps
   -3A''/A - 3(A')^2/A^2; both nonempty (B4r2.FRW-typed-both-live), so the
   r1 blanket "torsion-square" label is withdrawn and the payload describes
   the terms by actual type. The frames used are anholonomic (B0.anholonomy:
   2/6/8/6 nonzero anholonomy components on S2/FRW/SCH/KAS), so T = sT C is
   not zero even in the "torsion-free coordinate" reading.
5. **Certificates.** Script A: "SUMMARY 132A-r2: 7/7 PASS", exit 0, 3
   GUARD-FIRED controls. Script B (after the B5 widening): "SUMMARY
   132B-r2: 20/20 PASS", exit 0 (out-132B-r2.txt). Generator: PRE appH
   sha1 b4be25b72ac05927b6df8bb1ae4feace2ff8d9b7 (886271 B, unchanged),
   POST spliced sha1 0e873a20772ebb26557995e7197096466e6d1934 (890522 B,
   delta = 4251 = payload bytes exactly), 5/5 GUARD-FIRED, live file
   re-read identical. Compile certificate on the final payload bytes:
   ctrl and splice trees both compile (rc = 0), 0 Overfull \hbox > 2pt in
   either tree (one pre-existing 1.215 pt box per tree), 0 undefined and 0
   multiply-defined references, payload probe token 're-entry' 0 hits in
   ctrl and 3 in splice, temp tree deleted (cert-132-r2.txt).

Nothing is closed. DERIVED: nothing. Problem D remains OPEN, CRITICAL PATH,
PROGRAMME CONDITIONAL; the package records a bounded conditional negative
together with the convention pin that reconciles it with the accepted text.

## Target and status

- Problem D (ghost-operator specification) in the problem-ledger appendix,
  section `sec:status-D` (label verified live at appH L766). Ledger status
  lines (appH L768-772, re-verified byte-identical this round via the
  generator live re-read): "Status: OPEN. Priority: CRITICAL PATH.
  Completion: PROGRAMME CONDITIONAL." Edge: `D.ghost-matrix-match`.
- Original target: the ghost operator of the locked infrared block (the
  supplied M above, sec:status-F, unit-sphere R = +2 sign calibration,
  weight -2 from the Berezinian) is realised by, and its matrix origin is
  derived from, the matrix theory's ghost
  [X-hat^a,[X-hat_a, . ]] on fluctuations. Dependencies: none of the other
  critical-path problems; this package feeds the ghost block of the locked
  infrared operator.
- Classification: DERIVED - nothing. PROGRAMME-CONDITIONAL throughout; the
  bounded negative holds inside hypotheses (H1) vector module A.D, (H2)
  F = 0 with geometric frame/curvature data, over the four named frames,
  with the quadratic monomial test, for both global signs.
- Critical-path list re-derived from ch17 (L329-371) this round: A, B, C,
  D1, E, F, G-derived, N. Optional in-scope: H, I, J. D stays open; no
  label is touched anywhere by this package.

## Source reading

Digest + targeted reads (not a full scan). Digest recorded CURRENT at HEAD
84acd03 and re-checked CURRENT at submission; appH confirmed
unchanged (sha1 b4be25b7..., byte-identical to the generator PRE
line) and the anchor grep count re-verified 1 at submission. Read in full this round:
`review-r1.md`, `out-gk132-math-journal.txt`, `payload-132-r2.tex`,
`proposal-r1.md`; targeted live reads: appH L1616-1636 (the first-order
equivariant class paragraph: relations [S_cd,D_a] = eta_ad D_c - eta_ac D_d
and [D_a,D_b] = -T_ab^c D_c + (1/2)R_ab{}^{cd}S_cd + F_ab, the ghost
[X-hat^a,[X-hat_a,. ]], the matrix-equation display with the D_e coefficient
R_ab{}^{ae} and the identification R_ab{}^{ae} = -Ric_b{}^e with its recorded
verification list including Ricci-flat pp-waves, Schwarzschild, Kasner,
S^2 x R^2 and de Sitter), appH L1736-1748 (finite-N record with
R_ab{}^{ae}D_e = 12 D_b and the anchor L1744), the sec:status-D ledger block,
`reports/ledger.md` item-126 history (integration ordinal 53 at L1742, "the
first two brackets ... contracted double-commutator 12 D_b, F_ab = 0", the
gatekeeper note "own sympy Clifford model fully reproduced (s=+1 forced;
kinetic 0/3/2/4/1; Ric -12 eta)"), ch02 eq:christoffel/eq:riemann (L44, L53)
and the eq:riemann slot convention Ric_mn = R^r_mrn (J3). Labels verified to
exist exactly once: sec:status-D (appH L766), sec:status-F (appH L1998),
eq:christoffel (ch02 L44), eq:riemann (ch02 L53). Anchor
`\section{Problem E: signature}` grep-verified count 1. Carried duty from
the round-1 review: the protocol-3(a) full-scan obligation for integration
ordinal 58 attaches to the accepting verdict round; none is performed or
claimed here.

## Research and reasoning

### F2: the summation convention of the printed class relation

The printed class relation (appH L1619-1620) is
[D_a,D_b] = -T_ab^c D_c + (1/2) R_ab{}^{cd} S_cd + F_ab,
with [S_cd,D_a] = eta_ad D_c - eta_ac D_d (L1619), and the printed ghost is
[D^a,[D_a, . ]] with raised label (L1624). The matrix-equation display
(L1626-1630) prints the D_e coefficient of [D^a,[D_a,D_b]] as R_ab{}^{ae}
and records the identification R_ab{}^{ae} = -Ric_b{}^e, "checked as an
operator identity on the bundle in exact arithmetic" on Ricci-flat pp-waves,
Schwarzschild, Kasner and, non-Ricci-flat, S^2 x R^2 and de Sitter (L1630
region, re-read verbatim). L1742 records the finite-N Clifford contraction
R_ab{}^{ae}D_e = 12 D_b with Ric_b{}^e = -12 delta_b{}^e.

Re-derivation. Take standard Einstein summation: the raised pair of the
array is the eta-eta raise of the lowered frame components,
R_ab{}^{cd} = eta^{cc-prime} eta^{dd-prime} R_ab c' d' (diagonal frame
metric), so contracting a raised slot applies the corresponding eta weight.
The S branch of [D^x,[D_x,D_y]] re-enters the D component through
eta^{xx} R_xy{}^{de} [S_de, D_x] (sum over x,d,e; the 1/2 with the two
antisymmetric slots gives a coefficient 1). Substituting
[S_de,D_x] = eta_xd D_e - eta_xe D_d and using the antisymmetry of
R_xy{}^{de} in (d,e), the coefficient of D_e is
2 times (1/2) times sum_x eta^{xx} R_xy{}^{xe'} summed with the raised-slot
weights already inside the array; after the eta^{xx} contracts the lowered
x-slot the remaining sum is the weighted Ricci trace, so the re-entry
coefficient equals s_R Ric_y{}^e where s_R is the sign at which the class
array equals the eq:riemann components (eq:riemann: Ric_mn = R^r_mrn, so
sum_a eta^{aa} R_ayae = Ric_ye lowered; raising the output slot gives the
mixed tensor, and the identification with a minus sign is a choice of s_R,
not of the contraction).

This is not the r1 script reading and not J21. J21 (and r1's storage)
contracted the etas of [S,D] against ALL-lowered substituted components and
cancelled eta^{xx} against eta_{xd} before raising, reaching the unweighted
label trace sum_b R_bybx; that is legitimate algebra for the object U_xa,
but it is not the standard-summation reading of the printed R_ab{}^{cd}
with a raised pair. Under standard summation the eta factors of [S_cd,D_x]
are absorbed by the raised slots of the array itself, producing the weighted
contraction; the machine check B1r2.std-reentry-is-mixed-Ricci-all-frames-
all-xa verifies the weighted result as an operator identity (coefficient
matrix = s_R eta^{aa} RicL[x,a]) on all four frames, both signs of s_R and
s_T, both pair orderings, and all 16 (x,a), implemented by storing the
raised pair as the eta-eta raise (storage 'std' in script B) and computing
the double bracket as sum_a eta^{aa} ad(a, ad(a,.)).

Reconciliation of the two accepted passages. (i) L1630: the identification
R_ab{}^{ae} = -Ric_b{}^e is exactly the s_R = -1 case of the derived rule,
and the recorded Schwarzschild/Kasner verification is non-vacuous and passes
under the weighted reading: on those frames the re-entry vanishes exactly as
Ric does (B1r2, and the nonvacuity records: on SCH/KAS the diagnostic U is
nonzero somewhere while the class-standard re-entry vanishes identically
with Ric). This is the point J22 raised: the recorded verification "can only
have passed with an eta-weighted contraction", which is precisely the
standard-summation reading; no correction to L1630 is needed. (ii) L1742:
A7 computes the Clifford model with explicit 4x4 Lorentzian gamma matrices
(gam_a = i gamma_a^Dirac, {gamma_a,gamma_b} = 2 eta_ab checked): the
eta-weighted double bracket sum_a eta^{aa}[gamma_a,[gamma_a,gamma_b]] equals
12 gamma_b for every b (uniform), while the unweighted sum returns
{12,4,4,4} - non-uniform. The recorded uniform 12 (and the recorded ghost
spectrum "kernel the scalars and eigenvalues 12,8,16,4", reproduced exactly
by A7 on the 16 Dirac bilinears) is therefore the eta-weighted contraction:
the finite-N record uses the same convention as L1630, and both match the
class-standard reading. This closes F2 without touching accepted text.

Decision (F2 option (b) refined, recorded as a within-core convention pin):
the payload names the standard reading, presents the re-entry rule
s_R Ric_b{}^e, states the sign of the identification explicitly, and keeps
U = sum_b R_bxba as a named diagnostic with the F1 display; the "printed
(unweighted)" gloss and the Lorentzian "neither +Ric nor -Ric" clause are
removed. No PRIOR-CLAIM-ERROR referral: under the pin both accepted
passages are theorems of the printed relation, and their recorded
verifications are consistent (this round's checks reproduce their content).

### F1: the sign, and what the diagnostic is for

U_xa - Ric_xa = sum_b (1 - eta^{bb}) R_bxba = 2 sum_{eta_bb=-1} R_bxba
(frame-free identity A2, generic symbols, all (x,a); the -2 variant fails
and the failure mode 4 R_011-type difference is what the fired control
checks). Per frame, B1r2 confirms U = W + 2 Neg for all (x,a) on all four
frames, where W = sum_b eta^{bb} R_bxba equals the lowered Ricci tensor
exactly (weighted trace rule, check B1r2.W-rule). The diagnostic still
discriminates signatures (B1r2.lorentz-contrast: on Ricci-flat SCH/KAS, U
is nonzero somewhere while the class-standard re-entry vanishes), which is
retained in the journal but, per F2, the payload no longer argues the
negative (iii) from it - (iii) rests on the operator defects (B3r2), which
are convention-independent in structure (F5, J24).

### F3: re-pins and typing

Under storage 'std' (the pin) the B4 counts are unchanged (15/18 on S2,
75/90 on FRW, both s_R; B4r2.counts records all four rows): the counted
defect support is dominated by the T-type and Gamma-type first-order atoms
and the re-entry convention does not cancel it. The FLRW zero-order
coefficient is pinned as a convention output (Result item 4): the r1 number
-6A''/A - 3(A')^2/A^2 is the s_R = -1 reading (matches J19's hand value),
at s_R = +1 the A'' part cancels and -3(A')^2/A^2 remains. The typed probes
show both species live: curvature/anholonomy-only (sT = 0) keeps
-3(A')^2/A^2; torsion-only (curvature array off) keeps
-3A''/A - 3(A')^2/A^2; hence the payload sentence "first-order torsion terms
survive alongside zero-order curvature/anholonomy and torsion-square
content" replaces the r1 blanket "torsion-square", as F3 requires. The
anholonomy records (B0) justify naming curvature/anholonomy content even at
"vanishing" coordinate torsion: the frames are anholonomic so T = sT C is
nonzero.

### F4: test-scope closure (alpha-epsilon)

(alpha) The +2 identity is now tested directly for every (x,a) on every
frame (B1r2.diagnostic-identity-all-xa) rather than on sampled entries; the
r1 FLRW rows were already consistent (J4, J13) but the r1 check was an
existence check, and F4 is right that an identity claim needs the full
sweep. (beta) B1r2 runs the re-entry and diagnostic statements on all four
frames, all sign assignments, both pair orderings and all 16 (x,a), not the
r1 S2/FLRW pair. (gamma) B5r2 was widened from 2 frames x 2 assignments to
the full 4 frames x 8 assignments x 2 tflags (32 cells; out-132B-r2.txt
records per-cell counts, e.g. SCH 105/95 and KAS 86/71 for tflag 0 and 1
alike) and both B5r2 chk statements now quantify over all 32 cells. (delta)
The r1 t-flag model contaminated the symbol: t entered as if it shifted the
derivative label used in the principal-symbol test. The repaired model
adjoins D_a = e_a + t_a with t in the identity component only: A3 shows
[X+t,[X+t,v]] - [X,[X,v]] has zero principal symbol for every vector field
(fired control A3.zero-order-contamination-detected injects a
symbol-carrying perturbation to prove the guard has teeth),
and B5r2.symbol-untouched-all-cells confirms this on the full sweep;
per-frame t_a records are journal-printed for S2, FRW, SCH, KAS (SCH t is
nonzero, correcting the r1 silence; J15's "t_a = 0 on S2" applied only to
r1's frame choice and is replaced by the printed nonzero S2 value).
(epsilon) Script header expectation lines now state the r2 invariants.

### Comparison with the original target

The original target - the supplied M is realised by the matrix-theory ghost
- is NOT met and no label moves. What the package adds: a convention pin
that removes the r1 "convention open" caveat; a strengthened bounded
negative (iii) over a strictly larger hypothesis grid; typed defect content
replacing a blanket label; and the localisation of the obstruction to two
named missing completions of the class data (an S-valued ghost component,
and an order-zero completion A_a, F not 0), each an explicit next
calculation. Re-ranked avenues (derivation-first): (1) S-valued ghost
component: let the ghost act on A.D plus an S-valued 1-form sector and
derive the coupled (A_a, p_ab) system the matrix equation requires; positive
target = derive the Ric-cancelling endomorphism out of the class algebra
(the s_R = +1 cancellation found here is the sign to aim at). (2)
Order-zero completion: keep A.D, switch on A_a and F_ab with curvature
coupling, and test whether any assignment cancels the typed defect species
found by the B4r2 probes (the probe output is the target list). (3) Full
End(End) module: largest algebra, keep as third. (4) Other frames: weakest
- the negative is already sign-, ordering- and frame-typed-robust; more
frames add no structural data while (1)-(3) are open. The r1 "eta-weight
avenue" is removed: F2 resolved it as a convention, not a freedom. Transfer
note: the F2 pin (weighted re-entry = s_R Ric; uniform-12 Clifford trace)
is an input to any future use of the printed matrix equation, including the
pathfinder targets that cite L1626-1630 and to Problem F's use of the same
class.

## Claim classification

- Established identity/derivation: F1 +2 identity (three independent
  verifications); weighted-trace rule W = Ric; F2 re-entry rule
  s_R Ric_b{}^e (hand derivation + machine check all frames/signs/orderings
  /(x,a)); A7 Clifford traces (weighted uniform 12 vs unweighted
  non-uniform); symbol agreement B2r2; t-adjunction leaves the symbol
  (A3, B5r2); B4r2 typed decompositions; B0 curvature/anholonomy records.
- Conditional result (hypotheses H1+H2, four frames, quadratic grid, both
  global signs): the bounded negative (iii) "never equals M, for Q-M or
  Q+M"; the FLRW zero-order coefficient readings per s_R.
- Input (manuscript-supplied, not re-derived here): M, its R = +2 sign
  calibration and weight -2 (sec:status-F, sec:status-D); the class
  relations themselves; the finite-N 12 record (reproduced, not re-derived
  from the matrix model).
- Conjecture/mechanism: that avenues (1)-(3) can realise M (not claimed;
  listed as next calculations).
- Unresolved: any realisation of M from the matrix theory without
  retaining a truncating assumption; the class/frame selection from the
  dynamics; all status questions for D beyond this package.
- Literature: none cited or needed in this package; no citation is
  introduced, so none required verification (previous rounds: none carried).

## Proposed changes

### chapters/appH-microscopic-proofs.tex (single insertion)

One bounded block (one paragraph, two displays, one closing status
sentence) inserted immediately before the anchor line
`\section{Problem E: signature}` (current appH L1744; grep-verified count
1). Boundary quote (line the block precedes, unchanged): the anchor
section opens the Problem E ledger; the line before the anchor is the blank
line after the item-126 sentence ending "...closes none of D, D1, A."
(L1742 region, re-verified). Nothing existing is modified, moved or
deleted: the block is purely additive. KEEP guards in the generator assert
that the accepted passages stay byte-identical in the spliced file: the
identification phrase "R_{ab}{}^{ae}=-\mathrm{Ric}_{b}{}^{e}" (occurs
twice live) and the contraction "=12\,\mathbb{D}_{b}" (occurs once); the
generator's G5 step re-reads the live file and confirms it byte-identical
after splice generation. No status label, priority or completion string is
inside or adjacent to the insertion.

The block states, in order: the hypothesis scope (module A.D, F = 0, four
frames, all sign assignments and pair orderings); the convention pin
(standard Einstein summation, raised pair = eta-eta raise); (i) symbol
agreement; (ii) the re-entry rule s_R Ric with the identification-sign
sentence and the weighted-vs-unweighted Clifford contrast; the diagnostic
display U_xa = Ric_xa + 2 sum_{eta_bb=-1} R_bxba; (iii) the never-equals-M
negative with typed defect content and the FLRW display
-6A''/A - 3(A')^2/A^2 at the s_R = -1 reading (the payload states the
s_R = +1 cancellation in words); the repaired t_a sentence; the two named
missing completions; the sentence recording that the summation convention
is settled rather than left open; and the closing status sentence (Problem D
remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL). Right-margin: both
displays are display-style; the longest inline math is short; the splice
compile added 0 Overfull boxes above 2 pt (cert-132-r2.txt).

Payload (final bytes on disk, 4251 B, CRLF, ends with a blank line so the
splice preserves the blank line before the anchor section; injected below
verbatim from payload-132-r2.tex by script):
```latex
\paragraph{The ghost vector block on geometric frames: symbol agreement, Ricci re-entry under the class summation convention, and a bounded realisation gap (conditional; not closure).} Keep the variation direction and the overall sign pinned together: the metric perturbation is taken along \(g_t=g+t\,\mathcal{L}_{\xi}g\), and the overall sign is fixed by the unit-sphere calibration at \(R=+2\) recorded with the specification of the ghost operator in Section~\ref{sec:status-F}, which records that ghost as a supplied infrared input of the locked block of Section~\ref{sec:status-D}; since the ghost weight \(-2\) is insensitive to \(M\to-M\), both global signs are tested below. Let the vector fluctuation live in the module \(\mathcal A\cdot\mathbb D\) over a geometric background, with bare frame derivations \(\mathbb D_a=e_a\) (and, as a variant, with the Hermiticity measure term \(t_a=\tfrac12\mathsf T_{ac}{}^{c}\) of the class adjoined), \(\mathsf F=0\), torsion given by the anholonomy of the frame, and curvature the Levi-Civita curvature in frame components, conventions \eqref{eq:christoffel} and \eqref{eq:riemann}; write \(\mathsf R_{abcd}\) for the all-lowered frame components of the Riemann tensor and \(\mathrm{Ric}_{ab}\) for the Ricci tensor. Read the class relations with standard Einstein summation, the raised pair \(\mathsf R_{ab}{}^{cd}\) being the \(\eta\)-\(\eta\) raise of \(\mathsf R_{abcd}\). Then on the two-sphere, on the flat-sliced Friedmann background with scale factor \(A(t)\), on Schwarzschild and on Kasner, for every sign assignment of \(\mathsf T\) and \(\mathsf R\) and for both pair orderings: (i) the principal symbol of the ghost block \(\sum_a\eta^{aa}[\mathbb D_a,[\mathbb D_a,\cdot\,]]\) agrees with that of \(M\) on each frame component; (ii) the re-entry of the \(\mathcal S\) branch into the \(\mathbb D\) component carries the coefficient \(s_{\mathsf R}\,\mathrm{Ric}_{b}{}^{e}\), where \(s_{\mathsf R}\) is the sign with which \(\mathsf R_{ab}{}^{cd}\) is taken relative to the \eqref{eq:riemann} components: at the calibrated sign \(s_{\mathsf R}=+1\) it is \(+\mathrm{Ric}\) on every frame, Ricci-flat ones included, and cancels the endomorphism part of \(M\), while the identification sign \(\mathsf R_{ab}{}^{ae}=-\mathrm{Ric}_{b}{}^{e}\) recorded with the matrix equation is \(s_{\mathsf R}=-1\); the weighted reading is also the one under which the finite-\(N\) Clifford contraction \(\sum_a\eta^{aa}[\gamma_a,[\gamma_a,\gamma_b]]=12\,\gamma_b\) holds uniformly, the unweighted sum being non-uniform. By contrast the unweighted abstract-label trace of the lowered components, \(\sum_b\mathsf R_{bxba}\), a diagnostic and not the re-entry of the printed relation, obeys
\[
\sum_{b}\mathsf R_{bxba} \;=\; \mathrm{Ric}_{xa} \;+\; 2\sum_{b\,:\,\eta_{bb}=-1}\mathsf R_{bxba}\,,
\]
so the two traces differ exactly on Lorentzian frames, by twice the timelike-slot contribution; (iii) as a full operator the block does not equal \(M\) for any tested sign or frame: first-order torsion terms survive alongside zero-order curvature/anholonomy and torsion-square content, with the zero-order defect of the identification-sign reading containing on the Friedmann background the term
\[
-\frac{6\ddot A}{A}-\frac{3\dot A^{2}}{A^{2}}
\]
multiplying the constant time-component amplitude (at \(s_{\mathsf R}=+1\) the \(\ddot A\) part cancels while the \(\dot A^{2}\) part persists even in the torsion-free curvature reading), and adjoining \(t_a\) leaves the symbol untouched and both \(\mathcal Q\mp M\) defects non-zero in every tested sign assignment, \(t_a\) entering only the identity component of the commutator. The realisation of \(M\) by the matrix ghost on vector fluctuations is therefore decided against within this hypothesis class, and the obstruction is localised to two named completions of the class data: the \(\mathcal S\)-valued component of the ghost fluctuation, and the order-zero completion (\(A_a\), \(\mathsf F\neq0\)); the summation convention of the double bracket is settled above rather than left open. Nothing in this paragraph establishes the matrix-derived realisation of the ghost operator: Problem~D remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL.

```

No stale passages elsewhere: the token "re-entry" occurs nowhere in the
live chapters tree (cert probe, ctrl tree count 0), so no existing sentence
needs replacement; nothing in ch17 or the ledger contradicts the block
(re-read this round).

### Files unchanged by design

`chapters/ch17-agenda.tex`, the ledger section of the problem-ledger
appendix, `bib/`, all status labels: untouched. The block must not and does
not touch appH L1626-1630 or L1742 (it is inserted before the Problem E
anchor, textually after both).

## Verification scripts

All in this folder; run with `python -I` from this folder. Reproduction
pack (re-run command -> expected invariant output):

1. `python -I ghost_class_block_132A_r2.py` -> last line
   `SUMMARY 132A-r2: 7/7 PASS`, exit 0, exactly 3 `GUARD-FIRED` lines
   (A1.perturbed-generator-detected, A2.minus2-sign-rejected,
   A3.zero-order-contamination-detected); journal `out-132A-r2.txt`. Invariants: A2
   frame-free +2 identity for all 16 (x,a); A7 weighted Clifford double
   bracket uniform 12 gamma_b, unweighted mix [12,4,4,4], bilinear
   spectrum {0,12,8,16,4}.
2. `python -I ghost_frame_match_132B_r2.py` -> last line
   `SUMMARY 132B-r2: 20/20 PASS`, exit 0, 0 FAIL/Traceback/CONTROL-DEAD;
   journal `out-132B-r2.txt`. Key invariants: B0.curv records (S2
   Rscalar 2/r^2, Ric = g/r^2, RR(0,1,0,1) = +1/r^2; SCH/KAS Ric 0 with
   KAS Riemann nonzero; anholonomy counts 2/6/8/6);
   B1r2.std-reentry-is-mixed-Ricci-all-frames-all-xa PASS; B1r2.W-rule;
   B1r2.diagnostic-identity-all-xa PASS; GUARD-FIRED
   B1r2.minus2-identity-rejected; B2r2 4x8 symbol agreement;
   B3r2.match-{S2,FRW,SCH,KAS} NONE plus no-match-all-frames-std PASS;
   B4r2.counts (S2 15/18, FRW 75/90, both s_R); B4r2.FRW-zeroth-A0.sR-1
   = 3*(-2 A A'' - A'^2)/A^2 and sR+1 = -3 A'^2/A^2; typed probes both
   live; B5r2 per-frame t_a records (S2 -1/(2 r tan theta); FRW -3A'/(2A);
   SCH nonzero; KAS -1/(2t)), 32 count cells, two all-32-cell PASS lines.
3. `python -I gen_payload_132_r2.py` -> `OK spliced ->
   appH-spliced-132-r2.tex`, 5 `GUARD-FIRED` lines
   (C2-duplicate-anchor, C3-fake-ref, C4-lf-payload, C5-wrong-size,
   C6-kept-line-dropped), and the lines
   `PRE appH sha1=b4be25b7... sha256=d4ef9d54... bytes=886271` /
   `POST spliced sha1=0e873a20... sha256=41a8fd0c... bytes=890522
   (delta=4251, payload=4251)`; journal `out-gen-132-r2.txt`.
4. `python -I make_tree_132_r2.py` then `python -I run_cert_132_r2.py`
   -> `cert-132-r2.txt` ending `CERT-DONE`: both pass sets rc 0; ctrl and
   splice `overfull>2pt=0`, `undef=0`, `mult=0`; pages ctrl 448 / splice
   450; probe token `re-entry` ctrl 0 / splice 3; temp tree reported
   deleted. (Re-running deletes and rebuilds the out-of-repo temp tree; it
   never builds inside the repository.)
5. `python -I audit_escapes_r2.py` -> `AUDIT-ESCAPES-DONE problems=0`
   (escape hygiene of every r2 script: all regex first arguments compile;
   no mangled control-character constants).

Patcher scripts `fix_gen_regex_r2.py`, `fix_cert_regex_r2.py`,
`widen_b5_r2.py` record the in-place fixes they applied (each asserts its
target count before writing); they are audit trail, not re-run
requirements.

## Decisions Taken

- F2 (RESEARCHER-DECISION in the review): pinned standard Einstein
  summation with the eta-eta raised pair (option (b) refined) rather than
  (a) filing a PRIOR-CLAIM-ERROR against L1626-1630/L1742 or (c) leaving
  the convention "open" as r1 did. Reason: under the pin both accepted
  passages are theorems of the printed relation AND their recorded
  verifications reproduce (L1630 at s_R = -1; the uniform-12 Clifford
  trace holds only weighted, A7/B1r2). A referral would allege error in
  text that is correct under the standard reading of its own notation;
  leaving it open is what F2 blocked. Rejected: the J21 unweighted reading
  under standard summation - the etas of [S_cd,D_x] contract against the
  RAISED slots of the array, so the trace is weighted; that algebra
  computes a different object (U), kept here as the named diagnostic.
- Endomorphism-cancellation phrasing fixed at the calibrated s_R = +1
  (matching the R = +2 calibration of M); r1 conflated signs.
- B5 widened to 32 cells instead of rewording the payload t_a sentence:
  keeps the payload bytes (and its certificate) final and strengthens the
  claim over the whole frame list.
- Defect terms typed per the B4r2 probes (curvature/anholonomy vs
  torsion-square); blanket "torsion-square" withdrawn (F3).
- Compile probe switched to the token "re-entry" with whitespace
  normalisation (multi-word pdftotext probes wrap across lines; the r1
  cert lesson).
- Payload ends CRLF CRLF so POST = PRE + payload bytes exactly (final 4251
  B); note the r1 proposal recorded 3121 B for a 3111-byte payload - all
  sizes here are recomputed from bytes.
- Heredoc backslash protocol adopted: scripts carrying backslashes are
  written or patched outside the shell layer with verified line surgery
  (three latent single-escape bugs were found and fixed this round; the
  audit script proves the remainder clean).
- No status label touched; spacetime stays emergent (the block concerns
  operator realisation on supplied background frames; no fundamental
  metric or background-independence claim is made or needed).

## Milestone assessment

Routine: no MILESTONE.md trigger. Nothing is closed or derived on the
critical path; the package records a bounded conditional negative, a
convention pin reconciling it with accepted text, and certificates.

## Status-label recommendation

Critical-path list re-derived from ch17 (L329-371) and the problem-ledger
appendix this round: A, B, C, D1, E, F, G-derived, N. Affected labels:
NONE. Problem D stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; the
payload closing sentence restates exactly that.

## Author decision needed

None.

## Remaining open step

To close the original target one must derive, from the matrix theory's
ghost on fluctuations WITHOUT retaining a truncating assumption of (H1) or
(H2): either (a) the S-valued ghost component together with the coupled
(A_a, p_ab) system it forces, showing that the Ric re-entry and the
residual defects combine into the supplied M's endomorphism at the
calibrated sign; or (b) an order-zero completion (A_a, F nonzero) with a
curvature-coupling rule derived from the class algebra that kills both
typed defect species found by the B4r2 probes. Beyond either: the full
End module, and the selection of the class data and the frame from the
dynamics rather than by hand.

## Special instructions for the gatekeeper

- Carried duty: the protocol-3(a) full-scan obligation attached to
  integration ordinal 58 applies before the accepting verdict for this
  item; this proposal performed "digest + targeted reads" only and claims
  no full scan.
- Payload bytes are FINAL (4251 B; the generator prints the exact size and
  delta); the compile certificate was produced on exactly these bytes; any
  payload edit requires a fresh certificate.
- Re-derive first: the B1r2 mixed-Ricci re-entry rule vs J21 (the [S,D]
  etas contract against raised array slots, hence the weighted trace;
  check by hand on S2 and on FRW at s_R = +1), and A7's uniform-12
  Clifford claim.
- Verify the F1 sign (+2, not -2) independently, and that the payload
  sentence recording the identification sign s_R = -1 matches the appH
  L1630 wording; confirm the insertion touches neither L1626-1630 nor
  L1742 and no status label.
- Do NOT run `proposals/123-*/verify_ghost_op_123.py` (frozen by author
  kill-order). Script output is a check, not proof; re-derive the central
  identities.
- Must NOT be asserted from this package: realisation of M; closure of D,
  D1 or F; anything beyond hypotheses (H1)+(H2), the four named frames,
  the quadratic monomial test and both global signs; dismissal of the (ii)
  cancellation as a tautology (it is sign-conditional: it fails at
  s_R = -1 for the Ricci part); any status change.
- Page count moves 448 -> 450 in the splice tree (cascade of the inserted
  ~30 lines); this is recorded honestly and is not a cert criterion.
- If a byte-size check disagrees with the r1 proposal's recorded 3121 B,
  recompute from the bytes on disk (r1 payload is 3111 B); prefer
  byte-exact checks throughout.
