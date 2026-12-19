# Journal - item 235 (B.nonblock-h2-prove-locality-L-polyhomogeneous), round 1

Researcher working log. Incremental, timestamped. Every derived object is
recorded here as it is obtained, before it goes into proposal-r1.md.

---

## t0 - orientation (session start)

- Dispatch: item 235, round 1, target = frontier edge
  `B.nonblock-h2-prove-locality-L-polyhomogeneous` (Problem B, chain-3 head,
  rank 9). DERIVATION-FIRST: headline must be a positive derivation of Problem
  B's named missing input (analytic existence / locality of L under the H2
  non-blocking route) or an honest derivation-grade partial datum a later
  package consumes. Re-running item-232's model check is NOT a package.
- Read: MILESTONE.md (full), scratch/digest.md (navigation), frontier.yaml
  head (post-234 state: chain-3 head is THE recommended dispatch; coframe
  avenues parked/gated), item-232 proposal-r1.md (full).
- Item-232 record (accepted, record-only): model-level check locating the
  obstruction as OPERATOR EXISTENCE with slice-jumping coefficients; the
  self-adjoint extension at Sigma is NOT free (Friedrichs-type branch implicit
  at appH L2330; Vertman exotic terms consequential). Published machine leads
  named: Mazzeo-Vertman arXiv:1103.0448; Vertman arXiv:1301.7290;
  Bahuaud-Dryden-Vertman arXiv:1105.5119; Gilkey-Kirsten-Vassilevich
  hep-th/0101105.
- Next: read review-r1 of item 232, then the manuscript passages (appH
  Problem B ledger entry, sec:status-B items 215-218, ch17 criterion, the
  H2 route material), then the scout report, then begin derivation.
## t1 - sources read; target fixed (session ~+25 min)

- appH pin RE-VERIFIED by hashing: sha1 969868f3808857c3351b1ffa0e6d761311bc0b44,
  1,353,883 B, 6778 CRLF lines / 6778 LF. Matches the dispatch pin. chapters/ clean.
- Read IN FULL: MILESTONE.md; scratch/digest.md (navigation); frontier.yaml head
  (post-234 state); item-232 proposal-r1.md (full) and review-r1.md (full);
  appH L2185-2244 (Problem A Missing step tail + Problem B ledger label L2202-2205
  + Missing step L2225-2234); appH L2296-2340 (cone conventions L2303, branch
  L2330, tensor-kinetic normalisation); appH L2905-3018 (items 215/216/217/218 in
  full, incl. the exact statement of L at L2979 and the Dirac parity at L2994);
  ch17 L110-145 (Problem B criterion) and L660-690 (critical-path order + the
  ass:dictionary gate L671-676); scout 20261215-1733 (exec summary + Tasks 1-4);
  scout 20261214-0446 Route 1 (the model-operator route, verbatim target).
- The scout's Task-4 "no route" note (L88) is Problem B's Missing step per the
  F4 carry-over; weighed, it does not bear on the L-locality edge.
- TARGET FIXED. The derivation-first object is the scout 20261214-0446 Route-1
  "concrete first sub-step", ORIGINATED here as a proof, not restated:
  the model operator -d_r^2 - r^-1 d_r + r^-2 L_J on the flat cone, L_J a
  Sturm-Liouville operator on S^1 with a piecewise-constant jump at the 2n
  interface rays, with the extension at r=0 and the indicial roots explicit.
  This is exactly the interface-through-the-stratum object item 232 located and
  the frontier names as missing inputs (1) polyhomogeneous expansion,
  (2) name the extension, (3) interface control.
- Geometry fixed (this is where an earlier pass erred; re-derived here):
  the n-sheeted branched cover of the chart is the FLAT CONE of total angle
  2*pi*n, angular coordinate chi in [0, 2 pi n) periodic, metric dr^2 + r^2 dchi^2,
  measure r dr dchi. The slice {x^2=0} lifts to the 2n rays chi = j*pi,
  j=0..2n-1, EQUALLY spaced by pi, circumference 2 pi n. Free angular spectrum
  of -d_chi^2 on that circle: mu = k/n, k in Z (verified against the monodromy
  trace condition below).

## t2 — verification script reaches 29/29 PASS (r1 final)

Script: `verify235_r1_spectrum.py`, sha1 `9f7e08b5bc5d432d6df743c16133c5043c0c6355`, 19959 B.
Output: `verify235_r1_spectrum_output.txt`, sha1 `5e65107120e480623509630dc716ea9640776fdb`, 3721 B, exit 0.
Runtime ~3 min (well inside the dispatch cap).

### Rewrite chain (pre-fix bytes preserved, sha1 recorded)
| rev | file | sha1 | bytes | what changed |
|---|---|---|---|---|
| r1 | `verify235_r1_spectrum.py.bak` | `ccb5fe23d5ae3c8efa0881c83d792fbad962c340` | 18924 | original |
| r1a | `..._r1a.py.bak` | `d6a19880982d470776b632b2c6ced2f02a25d103` | 15205 | SL(2) construction fixed (C3a) |
| r1b | `..._r1b.py.bak` | `930e50d400d17aecb6daafe0c3c0abdb2c8a21e2` | 14736 | per-branch root scan + P1 FEM replace the FD delta scheme |
| r1c | `..._r1c.py.bak` | `9e7f22697465d764546429bdbf1eb430d1dbcf7b` | 19769 | C7a window/K; C8a m>=1 + new C8a2; C8c shape guard; C9 rebuilt as FEM eigenvector check |
| r1d | `..._r1d.py.bak` | `69f4b8750e80e15e8b4239037c66f27b32277bc2` | 19421 | C8c restated (max, not min, distance); C9a/C9b restated as convergence + parametric separation |

### Two CHECK BUGS found and fixed (math content was right, the assertion was wrong)
1. **C8a asserted the wrong range.** I claimed "all integers 0..8 stay branch roots".
   False at m=0: T(0) = (tau+1/tau) + (sigma/tau) ell = 2 + sigma pi for tau=1, which is not
   a branch target 2cos(pi k/n) for sigma != 0. The interface lifts the zero mode.
   Correct statement: integers m >= 1 stay roots (sin(m chi) vanishes at every ray, hence
   satisfies the transmission conditions for every sigma); m = 0 does not.
   Added C8a2 as the positive control for the lifted zero mode.
2. **C8c asserted a false separation.** I claimed "every non-integer root is OFF Z/n".
   At n=2, sigma=3 the root mu = 3/2 lies ON Z/2, so the min-distance claim fails at 0.
   The true statement is that SOME roots leave the lattice (max distance > 1e-3), which is the
   one that carries content: it says the interface spectrum is not a deformation of the free
   lattice spectrum by an integer shift. Restated as C8c-II with max distance.
   Also documented: mu = 3/2 is exactly the root generated by sigma = 3, since
   T(3/2) = (sigma/(tau mu)) sin(3 pi/2) = -sigma/(1.5 tau) = -2 iff sigma = 3.
3. **C9 was vacuous then wrong-tolerance.** The first version compared a derivative jump of 0
   against sigma*sin(m j pi) ~ 1e-16 — a floating-point identity, not a check. Replaced by a
   genuine P1 eigenvector test. The nodal interpolant of sin(m chi) is NOT an exact eigenvector
   (the P1 quadrature error is O(h^2), residual 3.3e-4 at K=200 -> 8.2e-5 at K=400, ratio
   0.250 = second-order convergence). Restated as convergence + parametric separation from the
   cos residual (ratio 8.2e-5), with cos as the positive control.

### Checks NOT yet exercised
C10 multiplicity uses `multiplicity_near` on FEM spectra; it passes but the tolerance is
loose. The radial/indicial computation (the actual missing input) is still to be done.

## t3 — radial / indicial script reaches 41/41 PASS

Script: `verify235_r1_radial.py`, sha1 `e0bb8314cba650f4a926ece069cb4a1fa72882a7`, 20974 B.
Output: `verify235_r1_radial_output.txt`, sha1 `aea6dfbbf809bf5d29c2a5e330f48052cf0226e3`, 6942 B, exit 0.

### Rewrite chain
| rev | file | sha1 | bytes |
|---|---|---|---|
| r1a | `verify235_r1_radial_r1a.py.bak` | `0fe431a99ed14abab9b6dd7726a2d2aaae32cc04` | 17667 |
| r1b | `verify235_r1_radial_r1b.py.bak` | `f12ee57e9f0b6fdd17d999f8241f9e824dccc2a7` | 17704 |
| r1c | `verify235_r1_radial_r1c.py.bak` | `2a04d16beb7f7ddf2e1841e2b3cb294bf4969a7f` | 18946 |

### Derivation bugs found in MY OWN check code (recorded, not hidden)
1. **R3a/R3c: I claimed the Liouville/trial substitution is an equivalence of the
   EIGENVALUE problem.** It is not. It is an equivalence of the quadratic FORM only:
   `||u||^2_{L^2(dr)} = int e^{2x}|g|^2 dx`, not `int |g|^2 dx`. The first version of
   R3c therefore predicted a bottom `mu^2 + pi^2/log(1/a)^2` that the numerics
   contradicted by 8 orders of magnitude. Fixed by stating only the form identity
   (verified exactly, up to the total derivative `(1/2)(g^2)'`) and dropping the
   eigenvalue prediction.
2. **The r-space P1 FEM is not viable across 12 decades.** With a graded mesh from
   a=1e-12 the stiffness/potential matrices lose all accuracy even for c=0, where the
   exact answer is `pi^2/(1-a)^2`. The first three revisions of R3c/R3d were measuring
   a conditioning artifact, not physics. Replaced by an exact trial-family argument.
3. **The closed-form 1/r^2 potential elements were wrong by a factor A.** Derived by
   r = A t; the naive `B^2/A - B - 2B log(B/A) + h` form also suffers catastrophic
   cancellation on a graded mesh (loses ~7 digits). Correct cancellation-free forms:
   `int_A^B hat_A^2/r^2 dr = A(rho^2 - 2 rho log rho - 1)/h^2`, etc., rho = B/A.
   Verified against `scipy.integrate.quad` to 1e-12 before being used.
4. **R4b used `fem_delta_spectrum` (which takes `abs`) instead of
   `fem_delta_spectrum_eig`.** That hid the negative angular modes entirely and made
   the sigma<0 census read "0 negative". Fixed.
5. **R2a used a logspace quadrature that cannot resolve a divergent integral** (the
   cutoff is itself a regulator). Replaced by the exact `sp.integrate` + `sp.limit`.
6. **R3f asserted `ln r` solves the REDUCED equation at c=-1/4.** False: the reduced
   solutions are `sqrt(r)` and `sqrt(r) log r`. `ln r` solves the unreduced equation
   at mu=0 (that is R1d). Fixed.
7. **R4a was vacuous** (`len(lc)>=1 or len(lp)>=1`, always true). Deleted; the census
   is now print-only and R4b carries the sigma<0 content.

### Census (print-only, n=2 and n=3, roots in [0,12])
tau=1 sigma=0: n=2 -> 1 limit-circle root (0.5); n=3 -> 2 (1/3, 2/3).
tau=1 sigma=3: n=2 -> 2 (0.7164, 0.8379); n=3 -> 3 (0.7164, 0.7746, 0.9099).
tau=1.7 sigma=0: n=2 -> 3 (0.1615, 0.5, 0.8385); n=3 -> 4.
tau=1.7 sigma=3: n=2 -> 3 (0.6063, 0.7537, 0.9543); n=3 -> 4.
The interface MOVES the low-lying angular eigenvalues off the free lattice Z/n.

## t4 — anchor verification, compile certificate, proposal written

- Anchor verified: "Problem~B therefore remains open, although the fixed-algebra
  first-law identity is established." occurs exactly once (whitespace-normalized) in
  `chapters/appH-microscopic-proofs.tex`; the following heading
  `\paragraph{Which first law is established (conditional; not closure).}` also occurs
  exactly once. `sec:status-B` is defined once.
- **`Assumption L` has NO `\label`.** Grepping `chapters/*.tex` for `ass:` labels shows
  `ass:dictionary` (ch03), `ass:emergent-op` (ch08), `ass:EE` (ch06) and others, but no
  label for the locality assumption stated inline at appH L2979. "Assumption L" is
  shorthand from the frontier/scout records, not a manuscript reference. The payload was
  corrected to say "the locality assumption stated above for coefficients that jump across
  the slice"; no `\ref` is used for it.
- Compile certificate (standalone, outside the repo, temp dir created and deleted):
  payload 3039 bytes, **0 Overfull lines**, **0 Undefined/LaTeX Error lines**, 1 page,
  two `pdflatex` passes against a replica of the book preamble. The `T(mu)` formula was
  moved from inline to a display before this run.
- `proposal-r1.md` written with all mandated sections.

---

# Round 2 — addressing review-r1 (ACCEPT WITH REQUIRED REVISIONS)

## t5 — round-2 dispatch, review read, r1 pin

- Dispatch: item 235, round 2. Review verdict ACCEPT WITH REQUIRED REVISIONS, findings
  F1 (blocking) … F10 (minor) + hygiene. Hard constraints held all round: proposal-r1.md
  BYTE-UNCHANGED (pin sha1 45eb0949afbf163151f0bd7921e61688566c4ac4, 30042 B — re-verified
  before and after all work); no manuscript file touched; no status/priority/completion
  label changed (Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL); no git
  write command; scripts kept fast.
- review-r1.md read IN FULL from disk (raw characters, not the HTML-escaped notification
  copy). All corrected replacement text sourced from the on-disk review.
- Backups made before any round-2 script edit (pinned-file supersession discipline):
  `verify235_r1_spectrum_r1e.py.bak` sha1 9f7e08b5bc5d432d6df743c16133c5043c0c6355 (19959 B,
  the r1 29-check spectrum script); `verify235_r1_radial_r1d.py.bak`
  sha1 e0bb8314cba650f4a926ece069cb4a1fa72882a7 (20974 B, the r1 radial script).

## t6 — spectrum-script F1 pack strengthening (the 3-vs-4 negative-mode investigation)

Goal (dispatch item 4): teeth checks for weak coupling + the touching-double-root lesson;
"the pack must not claim more than it tests".

- **C6b delimited.** The old label "attractive interface sigma<0: exactly 2n negative modes"
  over-claimed. Reworded to "n=2 sigma=-2 (strong coupling): 2n=4 negative modes at the
  tested point … NOT a general-sigma claim (see C6c/C6d/C6e)".
- **C6c added (the provable lower bound).** For tau=1 and sigma in {-0.01,-0.1,-0.5,-1,-2,-6}
  the k=0 branch equation tanh(nu pi/2)=|sigma|/(2 nu) has exactly one root: g'(nu)>0
  everywhere (monotone), exactly one sign change, and the root satisfies |T(i nu)-2|<1e-9.
  This is the tau=1 "at least one negative mode" statement — NOT "exactly 2n".
- **The 3-vs-4 subtlety (recorded, not hidden).** A naive sign-change scan at (2,1,-2) finds
  3 distinct roots (nu = 0.8822, 0.9962, 1.0715, one per target) but the FEM has 4 negative
  eigenvalues: mu=-0.9962 is DOUBLY degenerate. The "missing" fourth mode is therefore an
  eigenvalue DEGENERACY, not a touching root in the nu-scan. Cause: the monodromy polynomial
  p(T)=T_4(T/2)-1 has a double root at T=0 (no sign change), so the target-0 branch carries
  multiplicity 2. sympy gives p(T)=T^2(T^2-4)/2; review-r1 quotes T^2(T^2-4)/8 — the same
  root set {0 (double), +/-2} and the same "double root at T=0" conclusion, differing only by
  an overall constant (normalisation). C6f records this so the branch-scan root count is never
  read as the mode count.
- **C6d added.** FEM counts: "exactly 2n" holds at strong coupling (2,-6)->4, (3,-3)->6,
  (4,-2)->8 and FAILS in weak coupling (2,-.01)->1, (2,-.1)->1, (2,-.5)->1, (2,-1)->3,
  (3,-.3)->1 — all < 2n. This is the F1 delimitation, machine-checked.
- **C6e added.** tau!=1 witness (2,1.7,-0.01): branch census 0 AND an independent constrained
  P1 FEM (duplicated ray DOFs, constraint b_j = tau a_j by elimination) gives lowest
  mu = 0.1563 > 0 (form bounded below) — matches the gatekeeper's probe3 value exactly.
- **C6f added.** Positive control: naive sign-change 3, touching-aware 3, FEM 4 with a
  degenerate |mu|; monodromy double root at T=0 confirmed symbolically.
- A `count_negatives_full` (touching-aware) and `count_negatives_signchange_only` census were
  added; nu_max reduced 250->80 because cosh(250 pi) overflows the double range (all negative
  roots lie at nu < 4).
- Script: `verify235_r1_spectrum.py` sha1 042264bfed03b2e8519e423c778e7f85b953afe0, 30830 B,
  **38/38 PASS**, exit 0. Output sha1 cad3a659d1e2fd1e0036cea2cd0a3d9615580779, 5760 B.

## t7 — radial-script corrections (F4, F5, F1-docstring, dead code)

- **F4 (form equivalence).** R3a docstring, regime-table entries and the R3a check label
  reworded from "unitary … bottom of the radial spectrum is EXACTLY mu^2" to the form-
  equivalence statement (unitary L^2(dr) -> WEIGHTED L^2(e^{2x}dx); an equivalence of forms,
  not of the eigenvalue problem; the bump family shows unboundedness for lambda>1/4). Label
  renamed "form equivalence (Liouville map)".
- **F5 (weighted ratio).** R3c/R3d-f now use the weighted norm: ||u||^2 = e^{2X} J with
  J = int_0^W e^{2s}|g(s)|^2 ds, ratio = e^{-2X} bracket / J. New lambda=0.3 ratios at
  X=-10,-60,-200: -1.533e-65, -4.121e-22, -1.650e+100 (J=5.2754e+73).
- **F1 docstring.** The R3 header line "the attractive interface sigma<0 … which creates 2n
  negative angular modes" was itself an over-claim; reworded to the tau=1 k=0 lower bound +
  strong-coupling 2n + tau!=1 can-be-zero, citing C6b/C6c/C6d/C6e.
- **Dead-code decision.** `fem_1d_inverse_square` and `radial_lowest_eigenvalue` were defined
  but never called (verified by grep: 2 defs in the r1 backup, 0 in the current script, 0 call
  sites). REMOVED — they were residues of the abandoned graded-mesh FEM approach (t3 bug-2)
  and could mislead a future audit. Decision recorded here, per dispatch item 6.
- Script: `verify235_r1_radial.py` sha1 f927c22026e653c7033af79483fc151c6066fe60, 19902 B,
  **41/41 PASS**, exit 0. Output sha1 d0a58d048e7437930e7d3215a8d0016c2f84458e, 7136 B.

## t8 — re-runs and recorded outputs

- `verify235_r1_spectrum.py` re-run: 38/38, exit 0, output
  `verify235_r1_spectrum_output.txt` sha1 cad3a659d1e2fd1e0036cea2cd0a3d9615580779 (5760 B).
- `verify235_r1_radial.py` re-run: 41/41, exit 0, output
  `verify235_r1_radial_output.txt` sha1 d0a58d048e7437930e7d3215a8d0016c2f84458e (7136 B).
- Both sha1s and byte counts written into proposal-r2.md's verification table and reproduction
  pack; the r1 sha1s are preserved in the .bak chain.

## t9 — apply_r2_edits.py, proposal-r2.md, byte-count convention, compile

- `apply_r2_edits.py` (sha1 2872f3bdb4a17628e14c09615e519ed0f96b1c0f, 24010 B) reads
  proposal-r1.md fresh each run, asserts the r1 pin, applies **30 anchored edits** with a
  unique-anchor assertion per edit (fail-closed) and assert-before-write. Re-runnable: two
  consecutive runs produce byte-identical proposal-r2.md (diff-containment proof for the
  gatekeeper).
- `proposal-r2.md` sha1 08e0ab5a59a6d8355708f0d31804730589885609, 35119 B (delta +5077 B over
  r1). Corrections applied: F1 (Result claim 4, headline, claim-table item 7, frontier row 3,
  payload obstruction sentence = review snippet 1); F2 (payload "stated below in this section"
  = snippet 2); F3 (zero-mode exception under the tau=1 case = snippet 3; claim-table item 6);
  F5 (weighted ratio = snippet 5); F6 (payload "self-adjoint" -> "symmetric"); F7 (scout quote
  verbatim + 2n-ray refinement note); F8 (claim-table item 11 Hardy converse = external input);
  F9 (appH L2968-2972 -> Assumption L block L2979); F10 (2.5e-4 -> 2.9e-4, recorded 2.817e-04);
  hygiene (round-2 header, 38/38 count, verification table, reproduction pack, .bak chain,
  right-margin section, round-2 Decisions Taken 8-10). Two further F1 consistency follow-ons
  (not separately flagged by the review, added so no residual over-claim survives): claim-table
  item 13 and the Special-instructions scope limit now carry the `τ=1` qualifier.
- **Payload byte-count convention.** Round-2 payload = 3644 B measured LF, no trailing newline
  (3694 B CRLF; 3645 B with a trailing LF). Round-1 payload was 3039 B (the figure the r1
  proposal quoted); the gatekeeper's canonical-splice convention adds the anchor join and gave
  r1 delta 3084 B. Both conventions are recorded so the r2 splice delta is unambiguous.
- **Standalone compile certificate (round-2 payload).** Rebuilt the book preamble replica
  (documentclass 11pt openright; geometry paperwidth 7in / inner 0.9in / outer 0.45in; lmodern,
  microtype, amsmath/amssymb/amsthm/mathtools; setstretch 1.12; emergencystretch 2em) in a
  temporary directory OUTSIDE the repository (created and deleted; nothing written inside the
  repo), two pdflatex -interaction=nonstopmode passes, rc=[0,0]: **0 Overfull \hbox (total and
  >2pt), 0 Undefined/LaTeX Error lines, 2 pages.** 243 backslashes survive (item-144 check).
  The full canonical-splice certificate into appH remains for the gatekeeper's r2 verification
  (proposed integration ordinal 150, pending that check; full scan due at 153).
- proposal-r1.md pin re-verified AFTER all work: sha1 45eb0949afbf163151f0bd7921e61688566c4ac4,
  30042 B — BYTE-UNCHANGED.

## t10 — round-3 dispatch: R2-R6 script corrections, re-runs (41/41, 47/47)

- Round-3 dispatch received (final revision round). Gatekeeper r2 verdict: ACCEPT WITH
  REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/1.
  All ten r1 findings confirmed closed; both disclosed clarifications adjudicated IN MY
  FAVOR (7a monodromy constant T^2(T^2-4)/2, review-r1's /8 a verification artifact;
  7b the degeneracy refinement of the touching-root census).
- **R2 (script side).** verify235_r1_spectrum.py docstring L19 "Self-adjoint" ->
  "Symmetric for the L^2(dchi) pairing ... (symmetry only; self-adjointness would
  require the domain/extension argument)".
- **R3 (script side).** count_negatives_full and count_negatives_signchange_only
  docstrings rewritten to the adjudicated degeneracy account (review-r2 snippet 3):
  at (2,1,-2) both censuses give 3 distinct roots; the 4th FEM negative mode is an
  eigenvalue DEGENERACY from the monodromy double root at T=0 (JP eigenvalues +/-i
  distinct, (JP)^2=-I, sectors k=1 and k=3 at the same mu^2), not a touching root.
- **R4 (script side, radial).** The vacuous R3a2 tautology
  (simplify(1/4+cc-(cc+1/4))==0) replaced by 7 checks: R3a2a extracts the transformed
  constant from the ORIGINAL x-space density after removing the total derivative
  (red = expand(total - d(v^2)/2); red.coeff(v,2) = c+1/4, symbolic) and R3a2b runs
  the numeric chain c=mu^2-1/4, lambda=-c, K=1/4-lambda=mu^2 at mu^2 = 2.25, 0.81,
  -0.36, with R3a2c wrong-sign positive controls (lambda=+c gives K = -1.75, -0.31,
  0.86 != mu^2, must fail) that have teeth.
- **R5 (script side).** C8a3 added to the spectrum pack (n=2, tau=1, tol 1e-3):
  sigma=-2/pi -> T(0)=0 (DOUBLE target k=1,3) -> TWO FEM zero eigenvalues (nearest
  |mu| 2e-06, 3e-06); sigma=-4/pi -> T(0)=-2 -> ONE (2e-06); generic sigma=-0.5 ->
  T(0)=0.4292036732 (checked to 1e-9), NONE. Values verified against gatekeeper P9
  before encoding. DISCLOSED DEVIATION: dispatch R5 said "one and two" for
  (-2/pi,-4/pi); review-r2 snippet 4 / P9 and my verified FEM give TWO at -2/pi and
  ONE at -4/pi — followed the review + computation.
- **R6 (script side, radial).** R4b labels now carry "at the tested point(s)".
- .bak chain extended (pre-edit bytes preserved):
  verify235_r1_spectrum_r1f.py.bak 042264bfed03b2e8519e423c778e7f85b953afe0 (30830 B,
  the r2 final 38-check spectrum script);
  verify235_r1_radial_r1e.py.bak f927c22026e653c7033af79483fc151c6066fe60 (19902 B,
  the r2 final 41-check radial script). Both hashes re-verified after the edits.
- Re-runs: spectrum 41/41 PASS -> verify235_r1_spectrum.py
  5b3d9caee8f6db311efb90b6373b8737e8c72c21 (33202 B), output
  verify235_r1_spectrum_output.txt c8ade12006f222aaaa96a9c34c769cbedabe2fb6 (6222 B);
  radial 47/47 PASS -> verify235_r1_radial.py
  0782ced507db17d6f611775c7fd1929126560c32 (21030 B), output
  verify235_r1_radial_output.txt 5d26801166ae3c71e7914c4493f76a724c804f2b (8000 B).

## t11 — apply_r3_edits.py, proposal-r3.md, payload hash comparison, guards, pins

- apply_r3_edits.py sha1 7efa1abb883afda84fcd1959b861169d5e879b6f (15190 B): 16
  anchored edits (header, counts 41/41+47/47, R1 payload rewrap, R2 heading +
  transmission sentence, runtime note, Proposed-changes placement/byte-count facts +
  ordinal 150, verification table, .bak chain, four repro-pack rows, right-margin
  note, Decisions 11-14 incl. the author-facing payload_kit note). Fail-closed
  (unique-anchor asserts, assert-before-write), input pin verified before applying.
  Re-runnable: second run reproduces proposal-r3.md BYTE-IDENTICAL. Run output saved
  to apply_r3_edits_output.txt.
- proposal-r3.md sha1 0552752487d09505e400cdfa57f9de774c0bfd11, 39117 B (delta
  +3998 B over proposal-r2.md 35119 B).
- **R1 payload rewrap verified.** Extracted r3 payload (regex on the ```latex fence):
  sha1 de2e689b5e7534bfc31c0a5ddd0ad1e138af5ce7, 3644 B — BYTE-IDENTICAL to
  gatekeeper-r2_payload_rewrapped.tex (sha1 de2e689b5e7534bfc31c0a5ddd0ad1e138af5ce7,
  3644 B). 0 payload lines begin with "angle"; 243 backslashes survive (item-144).
- **payload_kit guards re-run on the final r3 payload** (saved to
  payload_kit_r3_guards_output.txt): to_crlf_payload gives 3698 B, CRLF=52 — matching
  the gatekeeper's INS record; guards CLEAN with ALL 22 positive controls firing
  (bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label,
  display-balance, inline-balance, brace-balance, long-inline, non-ascii, start,
  closer, closer-count, closure-claim, process-language, new-label, escape-tail,
  inline-split, double-backslash-cmd, orphan-name). CONFIG NOTE: the status sentence
  wraps across lines in the payload, so the closer must be
  b'Problem~B remains open\r\nand PROGRAMME CONDITIONAL.\r\n\r\n'; the unwrapped
  closer fails the 'closer' guard. The gatekeeper's splice report records
  "guards rewrapped: CLEAN", consistent with the wrapped-closer config.
- Author-facing note (dispatch requirement) recorded in proposal-r3.md Decisions
  item 11: the payload_kit escape-tail fragment list has a known false-positive class
  (ordinary English words at line start); no payload-side workaround exists; the
  content-neutral rewrap is the sanctioned fix.
- PINS AFTER ALL r3 WORK (re-verified): proposal-r1.md
  45eb0949afbf163151f0bd7921e61688566c4ac4 (30042 B) BYTE-UNCHANGED; proposal-r2.md
  08e0ab5a59a6d8355708f0d31804730589885609 (35119 B) BYTE-UNCHANGED. No file outside
  this proposals/ folder was written; no git write command was run.
