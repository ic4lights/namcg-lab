# Proposal 132-d-ghost-vector-block, round 1

## Result

For the first-order equivariant class of Section~\ref{sec:status-D} as printed
(relations \([\mathbb D_a,\mathbb D_b]=-\mathsf T_{ab}{}^{c}\mathbb D_c+\tfrac12
\mathsf R_{ab}{}^{cd}\mathcal S_{cd}+\mathsf F_{ab}\), ghost
\([\hat X^a,[\hat X_a,\cdot\,]]=-\mathbb D\)-double-bracket, class carried on the
module \(A\cdot D\)), the matrix-side ghost operator on **vector fluctuations over
geometric backgrounds** was tested against the specified infrared ghost operator
\(M\xi^\mu=g^{ab}\nabla_a\nabla_b\xi^\mu+R^\mu{}_\nu\xi^\nu\) (recorded with the
\(R=+2\) unit-sphere calibration in the Problem F alternate-scope paragraph, appH
L3232). Three outcomes, all symbolic-exact and reproducible:

1. **Principal symbol agrees** with the symbol of \(M\) on \(S^2\), FLRW,
   Schwarzschild and Kasner, for all eight sign/pair assignments and for the
   \(t_a\) variant. This is a consistency check of the *specified* principal
   symbol (L3232 "principal symbol \(g^{ab}\delta^\mu_\nu\)"), not new data.
2. **Curvature re-entry (new).** The \(\mathcal S\)-branch curvature re-entry into
   the \(\mathbb D\) component of the printed (unweighted) double bracket is
   \(\sum_b\mathsf R_{bxba}=\mathrm{Ric}_{xa}-2\sum_{b:\eta_{bb}=-1}\mathsf
   R_{bxba}\): it equals \(+\mathrm{Ric}_{xa}\) at the calibrated sign on
   positive-definite frames only, and on Lorentzian frames it is neither
   \(+\mathrm{Ric}\) nor \(-\mathrm{Ric}\) (FLRW spatial row:
   \(-\ddot A/A+2\dot A^2/A^2\) against \((A\ddot A+2\dot A^2)/A^2\)).
3. **Full-operator match fails (new).** As a full operator the ghost block never
   equals \(M\) (neither \(Q-M\) nor \(Q+M\)) for any of the 8 assignments on any
   of the 4 frames: first-order torsion and zero-order torsion-square terms
   survive; on FLRW the zero-order defect on a constant time amplitude contains
   \(-6\ddot A/A-3\dot A^2/A^2\). Adjoining the Hermiticity measure term
   \(t_a=\tfrac12\mathsf T_{ac}{}^{c}\) enlarges the defect (S² 15→18 monomials,
   FLRW 75→90) and leaves the symbol untouched.

This is a **bounded negative**: decided against within the named hypothesis class
(H1)+(H2) below; it closes nothing. The obstruction is localised to three named
completions of the class data (S-valued ghost component; order-zero completion
\((t_a,A_a,\mathsf F)\); \(\eta\)-weight convention of the double bracket), and a
ranked list of positive-aimed avenues is given. Problem D remains OPEN, CRITICAL
PATH, PROGRAMME CONDITIONAL; nothing was re-labelled.

## Target and status

- Edge: `D.ghost-matrix-match` (frontier chain 7, rank 22), named verbatim
  (reports/graph/frontier.yaml L426, src review-125-r1 avenue 1): "matrix-side
  vector-fluctuation spectrum match to box+Ric on a geometric background (would
  convert 'specified' into 'matrix-derived')". Parent status: the ghost is "a
  supplied input of the infrared sector and not a consequence of~\eqref{eq:Smicro}"
  (appH L1243-1245, live) and the specified form \(M=\mathrm{lap}+\mathrm{Ric}\)
  sits in the Problem F alternate-scope paragraph (appH L3232, live).
- Problem D ledger label (problem-ledger appendix, appH L768-772, verbatim):
  "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.
  Reduced-scope result: D2, imposed local Lorentz symmetry, supports only a
  scope-limited Presentation-B model; D remains OPEN and the matrix-derived
  criterion is unmet."
- Missing step (appH L797-808, verbatim, abridged to the clauses this package
  touches): "Derive \(\mathrm{SO}(3,1)\) from the matrix algebra alone, or state
  that Presentation~A is not ontologically prior ... Under D2, only explicitly
  scope-limited Presentation-B claims are available; specifying the full operator
  content does not close D or meet the matrix-derived criterion."
- Gating (ch17 L338-339): "D1 closure requires the \(\omega\), \(A_\mu\), \(B\),
  and ghost operators and the resulting field content to be specified." This
  package attacks the ghost-operator clause: it tests whether the matrix class
  *derives* the supplied \(M\) on vector fluctuations, and finds that within
  (H1)+(H2) it does not, with the gap localised. Classification: conditional
  computation inside a named class; **PROGRAMME CONDITIONAL**, no closure, no
  label change. Tier-A (from \eqref{eq:Smicro}) gates remain upstream and
  untouched.

## Source reading

digest + targeted reads. Digest CURRENT at HEAD 84acd03, `dirty-chapters: no`,
appH digest hash d4ef9d54dca1 = generator PRE hash (tree unmoved while working).
Read in full: appH sec:status-D (L766-1744: ledger label, Missing step, supplied
ghost paragraph L1205-1248, class paragraph L1616-1636, flat-space paragraph
L1638-1676, records L1704-1742); appH L3232 (alternate-scope paragraph: specified
\(M\), calibration, weight \(-2\)); ch02-preliminaries L40-55
(\eqref{eq:christoffel}, \eqref{eq:riemann}); ch17 L329-362, 740 (Problem D
criterion wording); frontier.yaml L423-452, 1677 (edge definition, carried
review-125 constraint); proposals/125-d-ghost-operator-smicro/review-r1.md
finding-1 constraint (via frontier quote; folder not re-executed);
proposals/123 folder **not run** (frozen by author kill-order).
Not a full scan; none of the triggers (definition/assumption/scope/status change)
applies to this payload.

## Research and reasoning

**Pinned data (review-125 finding 1).** Variation direction and overall sign are
pinned together: \(g_t=g+t\,\mathcal L_\xi g\), overall sign fixed by the \(R=+2\)
unit-sphere calibration recorded with the specification of \(M\) (appH L3232).
Because the ghost Grassmann weight \(-2\) is insensitive to \(M\to-M\), both
global signs (\(Q-M\) and \(Q+M\)) are tested everywhere.

**Script A (ghost_class_block_132A.py, 38/38).** From the printed class
relations, the ghost \(-2\) block on the module was derived symbolically: the
\(\mathcal S\)-component loop closes on \(\mathsf R\)-type couplings of the
\(\mathcal S\) components; the \(\mathcal S\to\mathbb D\) channels are first
order, \(-2\mathsf T\!\cdot\!p\) plus derivative-mixing (\(dp\)) terms; the
\(\mathbb D\)-block at \(\mathsf F=0\) carries the derivative term and the
curvature re-entry and **no** \(d\mathsf R\) zero-order term (A6); free-batch and
closure identities checked. Injected positive controls (wrong sign, dropped
\(\mathsf T\mathsf T\) term) both fire.

**Script B (ghost_frame_match_132B.py, 12/12).** Frames: \(S^2\) (radius \(r\)),
flat-sliced FLRW (scale factor \(A(t)\)), Schwarzschild (\(m\)), Kasner
\(p=(\tfrac23,-\tfrac13,\tfrac23)\), all orthonormal. \(M\) built as
\(g^{\alpha\beta}[\partial_\alpha N^\mu_\beta+\Gamma^\mu_{\rho\alpha}N^\rho_\beta
-\Gamma^\rho_{\alpha\beta}N^\rho]^{\!\text{proj}}_{\;a}+\mathrm{Ric}^\mu{}_\nu\)
in the conventions \eqref{eq:christoffel}/\eqref{eq:riemann} (\(R_{mn}=R^r{}_{mrn}\));
B0 checks: \(R=2/r^2\) (\(+2\) at \(r=1\)), \(\mathsf R_{0101}=1/r^2\), pair/
antisymmetry/Bianchi, FLRW \(R=6(A\ddot A+\dot A^2)/A^2\), Ricci-flat Schwarzschild
and Kasner with nonzero Riemann.

- **Methodology correction (recorded).** Raw quadratic-ansatz grading of the
  operator difference is NOT a valid principal-part test: first-order terms with
  \(1/x\)-type coefficients acting on \(\xi\propto Qx^2\) produce
  \(x\)-independent \(Q\)-monomials (observed: Kasner \(Q^0_{tt}\): ad2
  coefficient \(-2\) vs \(M\) \(-3\) at \(2Q\) normalization; probe_ddf.py). The
  principal part is therefore tested by the plane-wave test
  \(f=g\,e^{ikx}\), divide by the exponential, kill all \(k\)-degree \(\ge2\)
  coefficients of \(\mathrm{ad2}-M\) (symcheck). Full-operator equality is then
  decided by the quadratic-ansatz coefficient comparison of the **remaining
  lower part** (a polynomial-coefficient second-order operator difference is
  fully determined by its values on \(A_a+K_{a\mu}x^\mu+\tfrac12 Q_{\mu\nu}
  x^\mu x^\nu\), Poly over EX).
- **B1 re-entry:** \(\sum_b\mathsf R_{bxba}=+\mathrm{Ric}^{\text{low}}_{xa}\) on
  \(S^2\) at \(s_{\mathsf R}=+1\) (both pair orders), \(-\mathrm{Ric}\) at
  \(-1\); on FLRW neither sign at any assignment (row 1 and row 0 diagnostics
  recorded). The identity \(\sum_b\mathsf R_{bxba}=\mathrm{Ric}_{xa}-2
  \sum_{b:\eta_{bb}=-1}\mathsf R_{bxba}\) is the reason: the unweighted trace
  coincides with the \(\eta\)-weighted one only when there is no timelike \(b\).
- **B2 symbols:** sym-defect \(n=0\) for all frames, all 8 assignments, and the
  \(t_a\) variant.
- **B3 full match:** NONE in all 8 (frame × sign) cells for both \(Q-M\) and
  \(Q+M\).
- **B4 defect content (geometric reading \((-1,+1,0)\)):** \(S^2\): 15 (resp. 18)
  nonzero defect monomials for \(Q-M\) (resp. \(Q+M\)); FLRW 75 (90), with the
  zero-order term \(-6\ddot A/A-3\dot A^2/A^2\) on the constant time amplitude.
- **B5 \(t_a\) variant:** defect counts grow and equalize (S² 18/18, FLRW 90/90);
  symbol untouched (sym n=0). The Hermiticity measure term does not repair the
  match.

**Hypothesis class of the bounded negative.** (H1) the \(\mathbb D\) generators
act as bare frame derivations \(e_a\) (variant: \(+\,t_a\) identity),
\(\mathsf F=0\), \(\mathsf T=s_{\mathsf T}\times\)anholonomy (lowered),
\(\mathsf R=s_{\mathsf R}\times\)frame Riemann (both pair orders); (H2) vector
fluctuations in the module \(A\cdot D\) with bare amplitudes; tested on the four
frames; operator equality read on quadratic polynomial data (complete for
polynomial-coefficient second-order differences) with the plane-wave symbol test;
ghost fluctuation taken \(\mathcal S\)-free (D-block only). A structural remark
localises one axis: within the class the torsion cannot be removed by frame
choice on a curved background, because a torsion-free orthonormal Lorentz frame
forces \(g\) flat; so a frame redesign inside the class cannot kill the B3/B4
defect.

**Ranked avenues (positive-aimed first; author directives 2026-10-15/2026-11-20).**
1. *S-valued component of the ghost fluctuation* (review-125 avenue 2): script A
   exhibits \(\mathcal S\to\mathbb D\) torsion and derivative couplings, so the
   D-only truncation is an extra assumption, not a class consequence; closing the
   \((A_a,p_{ab})\) coupled system is a named missing step this package transfers
   its B2-B5 infrastructure to.
2. *Order-zero completion*: \(A_a\) and the \(\mathsf F\neq0\) sector (identity
   component of \(\mathsf F_{ab}\) shifts the zero-order defect; \(t_a\) already
   tested negative); the re-entry sign in (ii) is exactly the defect that an
   \(\mathsf F\) or \(A_a\) term could absorb on the sphere, and the B1 identity
   tells by how much.
3. *\(\eta\)-weight convention of the double bracket*: replacing the printed
   unweighted \(\sum_b\) by \(\sum_b\eta^{bb}\) makes the re-entry
   \(\mathrm{Ric}_{xa}\) in all signatures by the displayed identity; whether the
   class allows that weight is a definition-level question (flagged for the
   fundamentality agent, not decided here).
4. *Full End module beyond \(A\cdot D\)*.
5. *Other frames/backgrounds* — weakest: within (H1) the torsion defect is
   frame-class inevitable (remark above), so this axis alone reproduces the same
   bounded negative in further named classes.

Comparison with the original target: the edge asks whether the matrix ghost
reproduces box+Ric geometrically ("specified" → "matrix-derived"). Within
(H1)+(H2) the answer is no, with the gap localised to (1)-(3); conversion would
need one of those completions plus, upstream, the Tier-A route from
\eqref{eq:Smicro}.

## Claim classification

- Script A block relations, no-dR statement, closure checks: **established
  derivation** (symbolic, from the printed class relations; positive controls
  fire).
- B0 frame curvature values: **established computation** (standard GR in the
  manuscript conventions; internal cross-checks).
- B1 re-entry identity and the \(\pm\mathrm{Ric}\) signature split: **established
  computation** inside the stated convention (unweighted printed sum).
- B2 symbol agreement: **established computation**, and a **consistency check**
  of the specified principal symbol (L3232), not new physics data.
- B3/B4 full-operator mismatch and defect content, B5 \(t_a\) result:
  **established computations inside (H1)+(H2)+(frames)+quadratic test**; they
  bound realisation only within that class (not beyond it).
- The torsion-inevitability remark: **established** differential-geometric
  fact (integrable orthonormal frame ⇒ constant metric ⇒ flat).
- Avenues 1-5, localisation "to three named completions": **conjecture/
  mechanism** (unresolved), with the named completions read off the computed
  defect.
- \(M\) and its calibration: **supplied input** of the infrared sector (manuscript
  status), consumed not re-derived.

## Proposed changes

One file, one insertion. `chapters/appH-microscopic-proofs.tex`: insert the
payload paragraph at the END of Section~\ref{sec:status-D}, immediately before
the unique line

    \section{Problem E: signature}

(L1744; verified count 1 across all `.tex`). The anchor line and everything else
stay; nothing is deleted or reworded. The position follows the section's house
style for records (items 115-126 sit there; the last one, L1742, refers to "the
two relations of the class" from this position, so the payload's phrase "of the
class" has the same established reading) and preserves every anaphoric
antecedent ("the preceding class" at L1639 and "The preceding paragraph leaves
open" at L1678 are untouched; nothing after L1742 inside D refers back past the
insertion point).

Payload (`payload-132.tex`, 3121 bytes, CRLF after generator normalization;
displays unnumbered, no new labels, macros as in the manuscript:
`\mathbb D`, `\mathsf T/R/F`, `\mathrm{Ric}`, `\mathcal S`):

```latex
\paragraph{The ghost vector block on geometric frames: symbol agreement, re-entry trace, and a bounded realisation gap (conditional; not closure).} Keep the variation direction and the overall sign pinned together: the metric perturbation is taken along \(g_t=g+t\,\mathcal{L}_{\xi}g\), and the overall sign is fixed by the unit-sphere calibration at \(R=+2\) recorded with the specification of the ghost operator in Section~\ref{sec:status-F}, which records that ghost as a supplied infrared input of the locked block of Section~\ref{sec:status-D}; since the ghost weight \(-2\) is insensitive to \(M\to-M\), both global signs are tested below. Let the vector fluctuation live in the module \(A\cdot D\) over a geometric background, with bare frame derivations \(\mathbb D_a=e_a\) (and, as a variant, with the Hermiticity measure term \(t_a=\tfrac12\mathsf T_{ac}{}^{c}\) of the class adjoined), \(\mathsf F=0\), torsion given by the anholonomy of the frame, and curvature the Levi-Civita curvature in frame components, conventions \eqref{eq:christoffel} and \eqref{eq:riemann}. Write \(\mathsf R_{abcd}\) for the frame components of the Riemann tensor and \(\mathrm{Ric}_{ab}\) for the Ricci tensor. Then, on the two-sphere, on the flat-sliced Friedmann background with scale factor \(A(t)\), on Schwarzschild and on Kasner, for every sign assignment of \(\mathsf T\) and \(\mathsf R\) and for both pair orderings: (i) the principal symbol of the ghost block \(\sum_a\eta^{aa}[\mathbb D_a,[\mathbb D_a,\cdot\,]]\) equals \(g^{\mu\nu}k_\mu k_\nu\) on each frame component, i.e.\ it agrees with the symbol of \(M\); (ii) the curvature re-entry of the \(\mathcal S\) branch into the \(\mathbb D\) component is
\[
\sum_{b}\mathsf R_{bxba} \;=\; \mathrm{Ric}_{xa} \;-\; 2\sum_{b\,:\,\eta_{bb}=-1}\mathsf R_{bxba}\,,
\]
so on positive-definite frames (the two-sphere) the re-entry is \(+\mathrm{Ric}_{xa}\) at the calibrated sign and the double bracket realises the endomorphism of \(M\), while on Lorentzian frames the two traces differ and the re-entry equals neither \(+\mathrm{Ric}\) nor \(-\mathrm{Ric}\); (iii) as a full operator the block does not equal \(M\) for any tested sign or frame: first-order torsion and zero-order torsion-square terms survive, with the zero-order defect of the geometric reading containing on the Friedmann background the term
\[
-\frac{6\ddot A}{A}-\frac{3\dot A^{2}}{A^{2}}
\]
multiplying the constant time-component amplitude, and adjoining \(t_a\) leaves a non-zero defect in both tested frames while leaving the symbol untouched. The realisation of \(M\) by the matrix ghost on vector fluctuations is therefore decided against within this hypothesis class, and the obstruction is localised to three named completions of the class data: the \(\mathcal S\)-valued component of the ghost fluctuation, the order-zero completion (\(t_a\), \(A_a\), \(\mathsf F\)), and the \(\eta\)-weight convention of the double bracket. Nothing in this paragraph establishes the matrix-derived realisation of the ghost operator: Problem~D remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL.
```

Refs verified once each in the tree: `sec:status-D` (appH L766), `sec:status-F`
(appH L1998), `eq:christoffel` (ch02 L44), `eq:riemann` (ch02 L53). No duplicate
labels added (no labels added). Splice bookkeeping (gen_payload_132.py, live
bytes): PRE sha256 `d4ef9d54…698347af` bytes=886271 (== digest appH hash, tree
unmoved); POST sha256 `898b1f46763fe6f87a0f63777cca24efcc310ebb10d4833ca1ddcad3c0dc5f76`
bytes=889392, delta 3121 = payload. Stale passages: none found; the supplied-input
sentence (appH L1243-1245) and the specified-\(M\) paragraph (L3232) remain true
and are not modified; no text elsewhere claims a ghost-vector match on geometric
frames (grep over chapters/: "spectrum about flat space" and L1517-1530 treat the
spectrum, not a match of the block to \(M\)).

Compile certificate (right-margin directive 2026-11-26; out-of-repo scratch,
`$TEMP/build132`, full copy excluding only .git/scratch/proposals/reports — the
first copy attempt ignored `*.pdf` and broke graphicx inclusion; make_tree_132.py
encodes the fixed recipe): two `pdflatex -interaction=nonstopmode -halt-on-error
namcg-book7.tex` passes per tree, control vs spliced.
Cert (cert-132.txt, FINAL run, payload 3121 B at the new anchor; the trees were
rebuilt from the final bytes, appH delta=3121, figs pdf count 2): both pass2
rc=0; "Output written" ctrl 1 / splice 1; Overfull \hbox >2pt ctrl 0 / splice 0
(adds zero boxes above the 2pt threshold); exactly one overfull line in each
log, the same pre-existing box `Overfull \hbox (1.215pt too wide)` at appH lines
3437--3438 (ctrl) vs 3447--3448 (splice) i.e. shifted by exactly the 10 payload
lines; undefined/multiply references ctrl 0 / splice 0; payload-in-pdf: ctrl 0,
splice 3 occurrences of "re-entry" (the automated probe phrase "re-entry trace"
line-wrapped in the PDF text extraction; the rerun on "re-entry" is recorded in
cert-132.txt); PDF bytes 3297804 ctrl / 3303993 splice. Scratch build
(%TEMP%/build132) deleted after recording.

## Verification scripts

All in `proposals/132-d-ghost-vector-block/`. Reproduction pack (run from that
folder; `python -I` mandatory, no repo writes):

1. `python -I ghost_class_block_132A.py` → expect `SUMMARY 132A: 38/38 PASS`
   (exit 0); invariants: `A6.noF-dR-in-Dblock []`, controls
   `C1.poscontrol.wrong-sign-fires`, `C2.poscontrol.drop-TT-fires` PASS;
   recorded (not asserted) `A3.record S-loop/D.first-order` lines. Reference:
   out-132A.txt.
2. `python -I ghost_frame_match_132B.py` → expect `SUMMARY 132B: 12/12 PASS`
   (exit 0). Invariants: `B0.S2.Rscalar=+2/r^2`, `B0.S2.RR.0101=+1/r^2`,
   `B2.symbol-agreement-all-frames-assignments` PASS; `B3.match-±.<frame>: NONE`
   for all four frames; `B1.S2.sR=1.swap=0: RE=+RicL: True`,
   `B1.FRW.*: +RicL: False / -RicL: False`; `B4 ... n_def(Q-M)=15 n_def(Q+M)=18`
   (S²) and `75/90` (FLRW); `B5 ... 18/18, 90/90`, `sym-defect n=0`. Reference:
   out-132B.txt.
3. `python -I gen_payload_132.py` → guards `C1 payload-CRLF OK (bytes 3121)`,
   `G1 anchor-unique OK`, `G3 refs-resolve OK refs=[eq:christoffel, eq:riemann,
   sec:status-D, sec:status-F]`, both injected controls `GUARD-FIRED`
   (C2 duplicate anchor, C3 fake ref `eq:nope132`), PRE/POST hashes as above;
   emits `appH-spliced-132.tex`.
4. `python -I make_tree_132.py` (out-of-repo cert trees only; writes under
   %TEMP%; prints `figs pdf count ctrl=2`, `delta=3121`).
- Audit history: `patch_132B_r3..r6.py` (already applied; do not re-run),
  `probe_ddf.py` (diagnostic that exposed the dropped principal term and the
  1/x artifact), `ghost_frame_match_132B.v1-superseded.py` +
  `out-132B.v1-superseded.txt` (superseded v1, retained per pinned-file rule).
- **Do NOT run** `proposals/123-*/verify_ghost_op_123.py` (frozen, author
  kill-order); this package is independent of it (no code or number imported).

## Decisions Taken

1. **Anchor moved to end of Section D** (before `\section{Problem E: signature}`)
   rather than the initially planned flat-space anchor L1638: live reading showed
   L1639 "Take the flat point of the **preceding class**" would have its
   antecedent displaced by an insertion at L1638, and L1678 "The preceding
   paragraph leaves open…" blocks that alternative; the end-of-section slot is
   the section's own convention for new records and carries the precedent of
   L1742's "the two relations of the class". Routine (wording/scope of insertion
   unchanged).
2. **Calibration citation corrected to Section F.** Live grep: the
   "calibrated by the unit sphere at \(R=+2\)" wording exists only at appH
   L3232 (Section F alternate-scope paragraph), not in sec:status-D; the payload
   therefore cites `sec:status-F` for the specified \(M\)+calibration and
   `sec:status-D` for the supplied-input status (appH L1243-1245). Rejected: the
   initially drafted single `sec:status-D` citation (would have been a false
   attribution).
3. **Both global signs + pinned variation direction** per review-125 finding 1
   and the weight-\(-2\) insensitivity; the payload pins
   \(g_t=g+t\mathcal L_\xi g\) together with the calibration in one sentence.
4. **Plane-wave symbol test** instead of raw quadratic-ansatz grading for the
   principal part (artifact documented in Research; counterexample retained via
   probe_ddf.py output).
5. **Compare against lowered \(\mathrm{Ric}^{\text{low}}\)** (class contracts
   with \(\eta\)); mixed \(\mathrm{Ric}^\mu{}_\nu\) used only in the \(M\) build.
6. **\(t_a\) tested as an in-run variant**, not a separate package: within
   (H1)+(H2) it grows the defect and preserves the symbol; recording it here
   forecloses one named sub-avenue (part of completion (2)) at no extra cost.
7. **No equation numbers, no new labels, unnumbered displays, manuscript
   macros** — no equation-number shift anywhere in the book (the spliced build
   has 0 undefined/multiply references; page count grows only by the paragraph).
8. **(i) described as symbol agreement, not "derived match"**: the principal
   symbol is part of the supplied specification; the package's positive content
   is (ii) and (iii). Anti-overclaim decision.

## Milestone assessment

Routine. No critical-path step is derived; no milestone trigger applies. The
package converts one "conjecture/mechanism (untested)" item on the edge into a
bounded computed negative with a localised obstruction and ranked next steps,
which is progress on the edge but not a milestone.

## Status-label recommendation

Critical-path list re-derived from ch17 (L329-330: D CRITICAL PATH; OPEN) and
the problem-ledger appendix (appH L768-772): A, B, C, D1, E, F, G-derived, N.
Affected labels: **none changed**. D (and D1, F) remain OPEN / CRITICAL PATH /
PROGRAMME CONDITIONAL as printed; the payload restates D's current status only.

## Author decision needed

None. (Avenue 3 — allowing an \(\eta^{bb}\) weight in the printed double bracket
— is a definition-level question for the fundamentality agent and is recorded,
not pursued, here.)

## Remaining open step

To close the edge (let alone D): a realisation of \(M\) by the class ghost on
vector fluctuations **without retaining** the truncation that produces the
defect, i.e. derivation of the matched operator after including at least one of
(a) the \(\mathcal S\)-valued ghost component with the coupled \((A_a,p_{ab})\)
system, (b) the order-zero completion \((A_a,\mathsf F\neq0)\) with a rule for
its curvature couplings, or (c) a justified reweighting of the double bracket —
plus, upstream for the matrix-derived claim, the Tier-A route from
\eqref{eq:Smicro} (gated on G1/G2 per review-125). Within this package's class
none of these is present, so the original target ("specified" →
"matrix-derived") remains unmet and D stays OPEN.

## Special instructions for the gatekeeper

- Re-derive B1's trace identity from eq:riemann and the printed double bracket,
  and the FLRW row-1 mismatch numerically (any scale-factor probe), before
  accepting (ii); the whole payload claim rests on unweighted-vs-\(\eta\)-weighted
  trace.
- Verify the review-125 finding-1 constraint is honoured: variation direction
  and overall sign pinned in one sentence, both signs tested, weight-\(-2\)
  insensitivity stated.
- Confirm nothing is closed: the payload asserts no status change beyond
  restating D's printed status; the words OPEN/CRITICAL PATH/PROGRAMME
  CONDITIONAL must match appH L768-772 spelling ("PROGRAMME CONDITIONAL").
- Confirm the anchor line `\section{Problem E: signature}` is unique in the
  current tree and that the insertion keeps "the preceding class" (L1639) and
  "The preceding paragraph leaves open" (L1678) coherent.
- Re-run the cert off-repo (make_tree_132.py; keep figs/*.pdf — ignoring
  `*.pdf` reproduces the first-attempt fatal error); expect: both pass2 rc=0,
  "Output written" in both, 0 Overfull \hbox >2pt in each log with exactly one
  1.215pt overfull hbox in both (the same pre-existing box, appH 3437--3438 in
  ctrl vs 3447--3448 spliced, i.e. shifted by exactly the 10 payload lines), 0
  undefined/citation/multiply, and "re-entry" present in the spliced PDF text
  (3x) and absent in the control - note the two-word phrase "re-entry trace"
  line-wraps under pdftotext and must not be used as the probe string.
- Spacetime emergence: the four frames are consistency probes against the
  supplied \(M\); no route in this package makes the metric fundamental.
- Must not be asserted: any realisation of \(M\) by the class; any closure or
  advancement of D/D1/F; extension of the negative beyond (H1)+(H2)+the four
  frames+quadratic test data.
- Do not run the frozen 123 script; do not treat script A's recorded S-loop
  lines as asserted claims (they are records feeding avenue 1).
