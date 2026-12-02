# Proposal 156-a-full-reality-class-selection, round 2

Edge: `A.map.rank4-full-reality-class-selection`. Round 2 implements the gatekeeper's ACCEPT WITH REQUIRED
REVISIONS (`review-r1.md`, sha1 `1e87fd631ecfcb364745c6d58650fd71dfc2d663`, 17,206 B): all seven findings
F1-F7 are dispositioned below, each with the re-derivation that justifies the corrected wording. No payload
claim beyond the authorized corrections is added or removed; the r1 central results (locality cut, sigma-
regularity vacuity, uniform B-flow non-selection) survive with their statements repaired, not weakened.

## Result

The r2 payload bytes state, for the symmetric odd member S = G_{n,j,n+1} (n >= 1, m = 2j+1, deficiency
(inf,inf)) on the rank-4 A_{4,12} background with density rho = l^-2 r^-2 and core C_c^infty:

1. **(T1, corrected, established derivation.)** With the binding frontier wording
   `W\bar W=\mathrm{id}` preserved verbatim, the full reality class is R = {W U0 : W unitary, W Wbar = id},
   the bar now correctly defined as entrywise conjugation in a **J-real basis** for the conjugation
   J = C_-U_0 of defect data: J acts on phi-modes as G(k) -> conj(G(-k)), and W in R iff W J W = J,
   equivalently W is a symmetric unitary in a J-real basis (basis-dependent - derived and teeth-checked).
2. **(T2, corrected, established at the defect-data algebra level.)** Decomposability over a label =
   commutation with that label's diagonal algebra; the joint commutant of the label algebras of the **circle
   label**, s (the sheet label), y and sigma is exactly the labelwise multipliers (rank-nullity count;
   dropping any one label makes it strictly larger). A diagonal unitary obeys W Wbar = id **exactly when its
   phase is even under k -> -k** (both directions computed), so locality in all labels cuts R to exactly the
   phase orbit {M_{e^{i theta}} U0} with theta real and even under the circle-label reflection; the record's
   theta(y,sigma) phases are automatically even. Witnesses outside the orbit: the circle-label reflection
   k -> -k itself; a transposition of the two s-sheets (even n, equal fibre weight |nu_+|^{-1}); and a
   **globally defined band reflection** - sigma^{m+1} -> c^{m+1} + d^{m+1} - sigma^{m+1} on sigma in [c,d],
   identity outside, any fixed 0 < c < d - each a real involutive relabelling commuting with k -> -k, hence
   in R, each failing exactly one locality condition; one-sided classes pairwise distinct.
3. **(T3, corrected wording, established.)** Read as a smoothness condition on the sigma-symbol,
   sigma-regularity does not cut these witnesses: none is a phase, and each either has constant sigma-symbol
   or is not sigma-decomposable (the band reflection is the latter). Read as decomposability it coincides
   with sigma-locality.
4. **(T4, corrected end-location, established.)** [B,S] = 2 B^{n+1} D^m != 0 and the defect identity
   (S* - i)(e^{i alpha B} ghat) = -8 i alpha s qbar e^{2t} e^{i alpha B} ghat is exact; the right-hand side
   is **not square integrable at the large-t end of the fibre** (divergence at x = e^{-2t} -> 0, exponent
   -n-3 < -1; convergence at the other end is exponential), while ghat itself is; hence e^{i alpha B} does
   not preserve Dom(S_U) for any extension U: B-flow selects no subclass of ext(S), within or across R.
   Locality is stated as a condition on the data-level W in the flip basis, not on the extension operator
   U = W U0 (F7).
5. **(T5, unchanged.)** Within these criteria no point of the residual phase orbit is distinguished.

Nothing here closes Problem A; the payload repeats the record's non-closure sentence.

## F1-F7 dispositions (review-r1.md)

- **F1 (blocking) - circle label omitted, sheet index conflated with s.** DONE. Payload line 4 now reads, per
  the gatekeeper's corrected snippet, "the joint commutant of the label algebras of the circle label, \(s\)
  (the sheet label), \(y\) and \(\sigma\) is the algebra of labelwise multipliers." Re-derived with the four
  label diagonals (k,s,y,sigma): `C-commutant-dim` (dim^2 - rank = dim, i.e. commutant = diagonal algebra),
  `C-commutant-strictly-larger-without-all-labels` (dropping one label enlarges it - the r1 defect),
  `C-labels-separate-points`. A new guard `ban-sheets-index` (regex `sheet index`, 0x in live appH) plus an
  injected positive control prevents reintroducing "sheet index" as a separate label.
- **F2 (blocking) - divergence mislocated "at the puncture".** DONE. Payload line 14 now says "not square
  integrable at the large-\(t\) end of the fibre", the gatekeeper's snippet. Re-derived in sympy section E:
  fibre variable x = e^{-2t}, defect-norm integrand x^{lambda-2n-4} e^{-(nu/n) x^n} = x^{-n-3} * decay at
  x -> 0 (t -> +infinity): `E-diverge-at-x0` (int over [1e-8,1e-2] > 1e6), convergence at x -> infinity is
  bounded by int_1^inf x^{-n-3} (`E-converge-at-xinf`), the asymmetry control `E-end-is-x0-not-xinf`
  (I_low > 10 I_high), and ghat's own exponent lambda - 2 = n - 1 > -1 (`E-divergent-exponent`). A new guard
  `ban-puncture` (payload must not contain "puncture") with injected control.
- **F3 (blocking) - "whose symbols are constant" false for the band witness.** DONE. Payload line 8 is the
  gatekeeper's wording: "none is a phase, and each either has constant \(\sigma\)-symbol or is not
  \(\sigma\)-decomposable." Section D: `D-yshift-sigma-local`, `D-kref/sswap-sigma-local-const-symbol`,
  `D-band-not-sigma-decomposable` (band model fails to commute with the sigma diagonal), `D-yshift-not-phase`.
- **F4 (major) - band involution not globally defined; c, d unquantified.** DONE. Payload line 6 now states
  the globally defined version: "acting by \(\sigma^{m+1}\mapsto c^{m+1}+d^{m+1}-\sigma^{m+1}\) on
  \(\sigma\in[c,d]\) and by the identity outside, for any fixed \(0<c<d\), of the weight
  \(|\sigma|^m\mathrm d\sigma\)". Derived independently: Phi maps [c,d] onto [c,d], is a.e. involutive
  (sigma^{m+1} -> C - sigma^{m+1} is a reflection, an involution), and preserves the weight since in the
  coordinate u = sigma^{m+1} the weight is du/(m+1) (Lebesgue) and the reflection is u -> C - u. Numerics
  section C for m in {1,3,5}: `C-band-range`, `C-band-invol-a.e.`, `C-band-meas` (three test functions,
  rel. error < 1e-4), controls `C-band-moves-sigma`, `C-band-offband-fixed`, `C-band-clamp-needed` (the r1
  unclamped map fails off-band, exactly the review's point), and an exact finite model in the u-coordinate
  (`C-bandmodel-*`: symmetric uniform u-grid, reflection = index reversal, weights preserved exactly, not
  sigma-local, real => in R). The reflection acts on the positive half-line where the defect support
  (nu > 0 side) lives; c,d are existentially quantified "any fixed 0 < c < d" and are not claimed to occur
  in the record.
- **F5 (major) - J acts as G(k) -> conj(G(-k)); parity and circle witness.** DONE. (i) Derived J = C_-U0 =
  plain conjugation on flip-basis profile data (the two sigma-flips compose out: (C_- (U0 G))(y,sigma) =
  conj(G(y,sigma)), `B-C-equals-J-after-U0`), whose phi-mode expression is G(k) -> conj(G(-k)); payload line
  3 states this and the J-real-basis formulation, line 2 defines the bar in the J-real basis (r1's "entrywise
  conjugation in the flip basis" was the over-inclusive reading: in the flip basis J is conjugation COMPOSED
  WITH the mode reflection). (ii) Parity: W = M_{e^{i theta}} in R iff theta(k) = theta(-k); computed both
  ways - bar W = M_{e^{-i theta(-k)}} - numerics `C-even-phase-in-R`, `C-ysigma-phase-in-R`, control
  `C-generic-phase-not-in-R`; `B-plain-axis-all-phases-in-R` records that "any parity" holds only when J is
  plain conjugation (Pi = id axis). (iii) Circle witness: the reflection k -> -k itself (modelled as k ->
  2-k on {0,1,2}; real permutation), `C-kref-profile` (fails exactly the circle-locality entry),
  `C-kref-in-R`; the r1-style transposition k -> 1-k is shown NOT in R (`C-kswap-not-in-R`) with the control
  `C-naive-WWbar-misleads-on-k` (naive WWbar = I wrongly accepts it) - this is the fix of the r1
  k-axis R-membership controls the review flagged: the numerical predicate is now
  `inR(W,JM): allclose(W @ (JM @ conj(W) @ JM), I)` with the antilinear J, cross-validated against the
  independent vector-application check `W J W = J` on random vectors (`B-WWbar-equiv-WJW` for two distinct J
  models, with negative cases forced by `B-eqhas-negative-cases`). Payload line 6 additionally requires
  explicitly that the relabellings commute with k -> -k ("commuting with \(k\mapsto-k\)").
- **F6 (minor, prose) - epsilon = E.** DONE. This section (Decisions Taken 1) records epsilon = E: the
  record's transpose structure forces it, now also checked - `E-A-equals-BE` (A := (E+2)B equals B E
  exactly), `E-BE` ([B,E] = 2B); the script's Sop uses E, and `E-BS-epsE` asserts [B,S] equals its E+1
  variant (commutator checks insensitive to the B-commuting shift, as the gatekeeper noted).
  [B,S] = 2 B^{n+1} D^m != 0: `E-BS-nonzero` control for n in 1..4, j in 0..1.
- **F7 (minor, wording) - locality of W, not of U = W U0.** DONE. Payload line 15 now ends: "Locality is a
  condition on the data-level operator \(W\) in the flip basis, not on the extension operator
  \(U=WU_0\)." Kept as a neutral non-assertion (the payload asserts no positive non-locality of U0); the
  reason is recorded here: the reference extension is fixed by boundary data carried by defect profiles
  psi(t,sigma) non-constant in sigma, so the operator tying defect components together is not a sigma
  multiplier; no payload line depends on that stronger statement.

## Target and status

- Problem: A (matrix-to-modular map). Live verbatim (`chapters/appH-microscopic-proofs.tex` L16-20,
  re-read from working-tree bytes at this session's pin, sha1 `687abc1b2d2fea7151441f2f98599b46958d4f4c`,
  1,002,844 B): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME
  CONDITIONAL. The general matrix-to-modular map remains unproved. A scope-limited Presentation-B model may
  retain Assumption~\ref{ass:dictionary} and claims no derivation from the matrix model."
- Original target of the edge: non-positivity criteria inside the full reality class {W U0 : W Wbar = I}
  (locality, sigma-regularity, B-flow) select, or uniformly exclude, a point of R. Nothing here closes it:
  the residual phase orbit is undistinguished within these criteria (T5), and the record's non-closure
  sentence is carried verbatim in the payload closer.
- Classification: DERIVED for the edge (the criterion class answered - corrected statements per F1-F5 - with
  the orbit cut plus the bounded uniform non-selection below it). PROGRAMME CONDITIONAL for Problem A,
  unchanged. No other critical-path problem is affected; `ass:dictionary` is neither assumed nor mentioned
  (guard `ban-assumption`).
- Dependencies respected: reality-class wording of item 154 (binding form `W\bar W=\mathrm{id}` verbatim;
  WITHDRAWN forms `W#=CWC` / "theta even in sigma" not re-imported - guarded `ban-hash-form`, `ban-CWC`,
  `ban-even-in`); item 153 defect data; item 155 U-blindness (residual named as the post-composition phase
  orbit); items 152-155 extended, not contradicted.

## Source reading

digest + targeted reads; the compact digest was not relied on for freshness (vacuous-when-dirty on this
permanently-dirty tree). Read in full this round: `review-r1.md` (pinned above); this folder's r1 artifacts
`proposal-r1.md`, `payload_src_r1.tex`, `insert-r1.tex`, `verify_156.py`, `token_count_r1.py`,
`make_payload_r1.py` (all byte-pinned and re-verified unchanged by `diff_record_r1_r2.py`);
`chapters/appH-microscopic-proofs.tex` L1-30 (Problem A status block), L339-414 (items 152-155 record:
reality test at L361 - "UC_{-}U=C_{+}", U0 = sigma-flip, "e^{\mathrm i\theta}U_0 for every real function
\theta(y,\sigma)"; defect data psi, qbar, fibre norm; the two-line Missing-step anchor verbatim), plus every
sentence the payload restates; `scripts/payload_kit.py` (guard/cert/splice API re-used as in r1;
`python -I scripts/payload_kit.py selftest` -> SELFTEST PASS, 23 positive controls). `chapters/` live pin
re-hashed at session start, at splice time, and after the cert: `687abc1b...` / 1,002,844 B, unchanged. No
unreadable files. Full-scan protocol 3(c) NOT triggered: purely additive paragraph, changes no definition,
assumption, scope statement or status passage.

## Research and reasoning

Background, chart, measure, S, U0, defect data and labels are the integrated record (appH L326-409). All r2
corrections were re-derived from the record's definitions before the wording was written:

**J and the reality class (F5/T1, established).** Von Neumann: Dom S_U = {phi + g_+ + U g_+}, U: K_+ -> K_-
unitary; reality (record L361, item 154 form) reads U C_- U = C_+ with C the chart conjugation acting on the
data by sigma -> -sigma (and conjugation, C being antilinear by construction). On flip-basis data (U0 = the
sigma-flip (U0 G)(y,sigma) = G(y,-sigma)): J := C_- U0 acts as G -> C_-(G(y,-sigma)) = conj(G(y,sigma)) -
plain conjugation of flip-basis data, J^2 = I (the "two sigma-flips compose to identity" fact; index-checked
by `B-C-equals-J-after-U0`, `B-J2-id` for both J-models). Substituting U = W U0 into U C_- U = C_+ and
cancelling (U0 C_- = K, C_+ U0 = K, K = plain conjugation on the respective spaces) gives W K W = K, i.e.
(WJ)^2 = I, i.e. W Wbar = I with bar W := J W J - entrywise conjugation in a J-real basis (exists:
symmetrized pairs (e_k +- e_{-k})/sqrt 2; `B-realbasis-unitary`, `B-realbasis-J-real`). Basis dependence
teeth: `B-symunit-realbasis-in-R` + control `B-symunit-plain-not-symmetric` (a member of R not symmetric in
the original coordinates). In phi-modes, conjugation of coefficient functions maps mode k to conj of mode
-k, giving the payload's "G(k)\mapsto\overline{G(-k)}".

**Parity criterion (F5, established).** bar W for W = M_{e^{i theta}}: (bar W G)(k) = e^{-i theta(-k)} G(k),
so W Wbar = I iff e^{i theta(k)} = e^{i theta(-k)}. Numerics: even phase in R, generic (odd part nonzero)
not, theta(y,sigma) (k-independent) in R. Consequences carried into the payload: the orbit phases are the
even ones; every real theta(y,sigma) qualifies, so the record's reality family (L361) sits inside the
corrected orbit statement; and a circle-axis witness must commute with k -> -k (k -> 1-k fails:
`C-kswap-not-in-R`), while the reflection itself passes (`C-kref-in-R`).

**Joint commutant (F1, established at the record's label set).** With the four label diagonals
(k, s, y, sigma) as L^infty generators, the commutant equation X F_ax = F_ax X for all four is a linear
system; rank-nullity gives dim(ker) = dim^2 - rank = dim, i.e. exactly the diagonal algebra
(`C-commutant-dim`), strictly larger when any label is dropped
(`C-commutant-strictly-larger-without-all-labels`). Unitaries in it are M_{e^{i theta}}, so
Dec_full cap R = even-phase orbit exactly. Conditional ONLY on the record's label set being the full
label space of the defect data (if the matrix model refines it, the commutant recomputes - as in r1).

**Witnesses (F4/F5, established measure-theoretically).** A relabelling pullback that is real (0/1 matrix),
involutive, measure-preserving for the fibre weight, and commuting with k -> -k is in R: bar W = W and
W^2 = I give W Wbar = I; locality profile = one failed axis per witness. y-shift, s-sheet transposition and
k-reflection have constant sigma-symbol; the band reflection is not sigma-decomposable. Band reflection
(positive half-line, any fixed 0 < c < d): involutive a.e. and weight-preserving as computed above; exact
finite u-grid model included so the witness is a literal matrix (`C-bandmodel-real-in-R`,
`C-bandmodel-not-sigma-local`). Phase-orbit stability: M_phi W in R iff phi is constant on the relabelling
orbits (`F-invphase-stays-in-R`, controls `F-leftT/rightT-not-in-R`,
`F-genericphase-fails-where-inv-succeeds`); locality profile invariant under left/right multiplication by
phase multipliers. One-sided classes pairwise distinct (profiles differ in the unique failed axis).

**B-flow (F6/F2, established).** Sop built with epsilon = E; `E-defect-kernel` (S psi = i psi exactly, qbar
nu = mu = i on the record profile) and `E-defect-identity`
((S^* - i)(e^{i alpha B} ghat) = -8 i alpha s qbar e^{2t} e^{i alpha B} ghat) for n in 1..4, j in 0..1;
perturbed multipliers detected. L2 end analysis as in F2 disposition; hat g itself square integrable at both
ends (exponent n-1 > -1 and exponential decay). Domain conclusion as r1/gatekeeper: hat g in K_+ lies in
every Dom(S_U); Dom(S_U) subset Dom(S^*); the defect identity's RHS not in L2 rules out preservation -
e^{i alpha B} Dom(S_U) not contained in Dom(S_U) for every extension U: uniform non-selection, within or
across R. No matrix-side premise used; nothing fundamentalized (spacetime stays emergent: the fibre is a
momentum-fibre statement about extension domains).

**Comparison with the original target.** Unchanged from r1: the criterion class is answered completely
(cut + uniform non-selection + residual identified), which is the edge's question; Problem A itself remains
OPEN and PROGRAMME CONDITIONAL.

## Claim classification

- Established derivation: J = C_-U0 = conjugation (flip basis) with phi-action G(k) -> conj(G(-k));
  W in R iff WJW = J iff W Wbar = I (bar = conjugation in a J-real basis); diagonal criterion with k-parity;
  joint commutant = multipliers (four labels); witnesses real/involutive/measure-preserving/commuting with
  k -> -k hence in R with one-axis locality failure; band reflection globally defined, a.e. involutive,
  weight-preserving for |sigma|^m dsigma; sigma-regularity vacuity statement (F3 form); [B,S] = 2 B^{n+1}
  D^m != 0; defect kernel and defect identity exact; RHS not in L2 at the large-t fibre end (all n >= 1,
  alpha != 0) while ghat is; e^{i alpha B} domain non-preservation for every U; epsilon = E.
- Conditional: the label space is the record's (s, y, sigma, circle label) - commutant recomputes under a
  matrix-side refinement (stated in the payload scope sentence "for this background and this density only").
- Input (record): background, chart, Omega, density, core, defect data psi/qbar, fibre weights 1/|nu|,
  sheet coexistence for even n, reality family e^{i theta(y,sigma)} U0.
- Conjecture/mechanism: none used.
- Unresolved: any criterion distinguishing a point of the even-phase orbit; Problem A's original target
  (general matrix-to-modular map).

## Proposed changes

One file: `chapters/appH-microscopic-proofs.tex` (live pin `687abc1b2d2fea7151441f2f98599b46958d4f4c`,
1,002,844 B). Purely additive: a 16-line paragraph spliced immediately BEFORE the unique two-line anchor

    \paragraph{Missing step.}
    An error-controlled identification

(quote of boundary: anchor occurs exactly once, at PRE byte 60,516 line 401; bare `\paragraph{Missing step.}`
9x elsewhere - untouched; everything before/after the splice point byte-identical; POST = PRE[:60516] +
insert-r2.tex + PRE[60516:], verified). Closer token `do not close Problem~A.` count 7 -> 8. All existing
text, equations and labels stay; nothing is removed, no equation replaced. No new `\ref`/`\cite`/`\label`
(guarded), so no label hygiene risk; citecheck N/A (no bib entries). No stale passages elsewhere: r1 was
never integrated, so these bytes are the first instance of this paragraph.

Payload (payload_src_r2.tex -> `to_crlf_payload` = insert-r2.tex, sha1 `f86343f7514e7c1f8307e40da0aaccd63ef9eaac`,
3,405 B, CRLF=17):

```latex
\paragraph{Non-positivity criteria on the full reality class: locality cuts it to the phase orbit, and the flow of \(B\) is not an extension selector.}
On this background, with this density and core, write the full reality class of \(\mathrm{ext}(S)\) as \(\mathcal R=\{WU_0: W\ \text{unitary},\ W\bar W=\mathrm{id}\}\), the bar being entrywise conjugation in a real basis for the conjugation \(J=C_{-}U_0\) of defect data.
On \(\varphi\)-modes \(J\) acts as \(G(k)\mapsto\overline{G(-k)}\), and \(W\in\mathcal R\) iff \(WJW=J\), equivalently \(W\) is a symmetric unitary in a \(J\)-real basis.
Decomposability over a label is commutation with the diagonal algebra of that label, and the joint commutant of the label algebras of the circle label, \(s\) (the sheet label), \(y\) and \(\sigma\) is the algebra of labelwise multipliers.
A diagonal unitary obeys \(W\bar W=\mathrm{id}\) exactly when its phase is even under \(k\mapsto-k\), so locality in all labels cuts \(\mathcal R\) to exactly the phase orbit \(\{M_{e^{\mathrm i\theta}}U_0\}\) with \(\theta\) real on label space and even under the circle-label reflection, every \(\theta(y,\sigma)\) being such a phase.
Dropping one locality condition strictly enlarges the class: the reflection \(k\mapsto-k\) of the circle label, on which the defect measure is constant, a transposition of the two \(s\)-sheets where they coexist for even \(n\) with equal fibre weight \(|\nu_+|^{-1}\), and the band reflection acting by \(\sigma^{m+1}\mapsto c^{m+1}+d^{m+1}-\sigma^{m+1}\) on \(\sigma\in[c,d]\) and by the identity outside, for any fixed \(0<c<d\), of the weight \(|\sigma|^m\mathrm d\sigma\) are each real involutive relabellings commuting with \(k\mapsto-k\), hence in \(\mathcal R\), and each fails exactly one locality condition.
The resulting one-sided classes are pairwise distinct, and the sheet class is present only when two sheets coexist.
Read as a smoothness condition on the \(\sigma\)-symbol, \(\sigma\)-regularity does not cut these witnesses: none is a phase, and each either has constant \(\sigma\)-symbol or is not \(\sigma\)-decomposable.
Read as decomposability in \(\sigma\) it coincides with the \(\sigma\)-locality condition.
For the flow of \(B\) the obstruction is uniform: \([B,S]=2B^{n+1}D^m\neq0\), and for \(\hat g\in\ker(S^*-\mathrm i)\), with \(\bar q=4^n(-1)^ns^n(-\mathrm i\sigma)^me^{2nt}\),
\[
(S^*-\mathrm i)(e^{\mathrm i\alpha B}\hat g)=-8\mathrm i\alpha s\,\bar q\,e^{2t}\,e^{\mathrm i\alpha B}\hat g,
\]
whose right-hand side is not square integrable at the large-\(t\) end of the fibre for any \(\alpha\neq0\) and any \(n\ge1\), while \(\hat g\) itself is, so \(e^{\mathrm i\alpha B}\mathrm{Dom}(S_U)\) is not contained in \(\mathrm{Dom}(S_U)\) for every extension \(U\): \(B\)-flow behaviour selects no subclass of \(\mathrm{ext}(S)\), within or across \(\mathcal R\).
The \(\tau\)- and \(\varphi\)-flows do act on \(\mathrm{ext}(S)\), but the \(\tau\)-fixed class is empty and the \(\varphi\)-fixed class non-singleton, and \(\sigma\)-regularity constrains at most the smoothness of \(\theta\), so within these criteria no point of the residual phase orbit is distinguished. Locality is a condition on the data-level operator \(W\) in the flip basis, not on the extension operator \(U=WU_0\).
These statements are exact for this background and this density only, and do not close Problem~A.
```

Lines vs r1: changed exactly at authorized lines {2,3,4,5,6,8,14,15}; lines 1,7,9,10,11,12,13,16 (closer)
byte-identical to r1 - mechanically proven by `diff_record_r1_r2.py`. Right margin: token audit maxinline 61
(= r1 baseline, the untouched display-adjacent inline in line 2); longest NEW inline is 49 chars
(`\sigma^{m+1}\mapsto c^{m+1}+d^{m+1}-\sigma^{m+1}`); spliced build: 0 Overfull \hbox >= 2pt (cert scan).

## Verification scripts

All in this folder; run with `python -I` from the folder (ROOT resolution in make_payload_r2.py).

1. `verify_156_r2.py` -> `verify_156_r2.out`: sections A (nu supports/multiplicities), B (J models, J-real
   basis, antilinear predicate cross-check), C (four-label commutant rank-nullity, locality profiles,
   parity criterion, kswap-vs-kref R-membership, band reflection continuum + exact u-grid model), D (F3
   sigma-decomposability), E (sympy: epsilon = E, defect kernel/identity, F2 end-location, [B,S] nonzero),
   F (phase-orbit stability). Invariants: 201 `OK` lines, `FIRED = 65 / 65`, `ALL PASS`. Re-run expected to
   reproduce exactly (seeded rng, default_rng(156)).
2. `token_count_r2.py`: pins `maxinline 61`, `MAXINLINE-OK <= 61`, closer 1, inline delimiters 59/59,
   displays 1/1, and the r2 token multiset `\bar:4 \sigma:15 \alpha:5 \neq:2 \varphi:3 \tau:2 \theta:4
   \nu:1 \hat:4` (kit regex semantics).
3. `make_payload_r2.py` -> `make_payload_r2.out` (+ `run2_stdout.txt`): `payload guards: CLEAN`; 23 kit
   standard controls fired (bom..token-count:\bar, see run2_stdout lines 5-26); TOKEN-PINS-OK;
   escape-survival OK; CTRL-CUSTOM = 12 / 12 (9 EXTRA injections incl. new `ban-sheets-index`,
   `ban-puncture`; token-count revert control `\varphi->\varph` proving the pin delta is live; closer
   duplication); PRE-OK 687abc1b/1,002,844; ANCHOR-OK unique at PRE byte 60,516 line 401;
   CLOSER-DATA-OK 7 -> 8; writes `insert-r2.tex` and `appH-spliced-r2.tex` (idempotent).
4. `diff_record_r1_r2.py`: r1 artifact byte-pins (payload_src_r1 e854c34d.../2,841; insert-r1
   267dfa70.../2,859; appH-spliced-r1 0595bd00.../1,005,703; proposal-r1 23784e76.../28,265) all PIN-OK;
   `DELTA-OK ... authorized lines [2, 3, 4, 5, 6, 8, 14, 15]` (line-count equality + per-line set difference
   both directions + opcode filter allowing only equal/replace); `FIRED = 6 / 6` (closer mutation, line
   added, authorized revert, line-1 mutation, closer removal, line-7 mutation).
5. Certificate (out-of-repo scratch, tree replaced by `appH-spliced-r2.tex`):
   `python -I scripts/payload_kit.py cert C:/Users/redgi/AppData/Local/Temp/cert156r2 chapters/appH-microscopic-proofs.tex=proposals/156-a-full-reality-class-selection/appH-spliced-r2.tex --probe "band reflection" --probe "extension selector"`
   -> `cert_r2.out`: `CERT PASS`, rc=[0, 0, 0, 0], undefined citations 0, undefined references 0, multiply
   defined 0, Overfull hbox total 0 (max 0.000pt, none >= 2pt), 483 pages, probes 'band reflection' 1 /
   'extension selector' 1, trailing-space control FIRED, scratch trees removed.
6. `python -I scripts/payload_kit.py selftest` -> SELFTEST PASS (23 positive controls).

Reproduction pack (re-run commands -> expected invariant lines):

    python -I verify_156_r2.py            # last two lines: "FIRED = 65 / 65", "ALL PASS"
    python -I token_count_r2.py           # "maxinline 61", "MAXINLINE-OK <= 61", "closer 1"
    python -I make_payload_r2.py          # "payload guards: CLEAN" ... "CTRL-CUSTOM = 12 / 12", "DONE"
    python -I diff_record_r1_r2.py        # "DELTA-OK ...", "FIRED = 6 / 6", "ALL PASS"
    # cert: see item 5                                  # "CERT PASS", "483 pages", probes 1/1

Artifact pins (r2, new this round):

    payload_src_r2.tex    3efd1e764d8d5bb68edbd49dae465a0430dd3bb0    3,387 B
    insert-r2.tex         f86343f7514e7c1f8307e40da0aaccd63ef9eaac    3,405 B   (= to_crlf_payload(payload_src_r2.tex))
    appH-spliced-r2.tex   3b8a0847add90974400a864fbdb4a8dc6bd87e8c  1,006,249 B (= PRE + insert, verified)
    make_payload_r2.py    d1628062b3bb564c058bc90af9359e2b3e0170cb    4,456 B
    make_payload_r2.out   00bb03788f683786d056c7ce5335c23c0d2d432d
    token_count_r2.py     3fa029a6b546fb370ce904398a73549627002cc6
    verify_156_r2.py      1ea1461b7dbc591e511bce8a4b38844dd571dee8   18,151 B
    verify_156_r2.out     799b5264cc1b05661537860da154bd66e0ff4bb3    8,568 B
    diff_record_r1_r2.py  f6122ba01e4e7967a3bf43cfd0e5c06195180242
    run2_stdout.txt       5fbaa8bd7ed954cf23e9e51f53931dfd0c324bd7
    cert_r2.out           05c97cd4ad761b238439883bb7ed4308e82fce83

## Decisions Taken

1. **epsilon = E** (F6): payload uses neither epsilon nor E; the script's Sop now uses E, `E-A-equals-BE`
   records the record-forced identity A = B E, and `E-BS-epsE` proves the [B,S] checks are insensitive to
   the E -> E+1 shift (gatekeeper's observation, now an assertion). Rejected: keeping E+1 silently (r1
   script state) - the review says the record forces E; recording the identity is stronger than switching.
2. **J-real-basis bar (line 2)** replaces r1's "entrywise conjugation in the flip basis": derived fact is
   J = conj o (mode reflection) in the flip basis, so entrywise conjugation in the flip basis is NOT J
   (that reading made r1 line 5 over-inclusive, F5). The binding phrase `W\bar W=\mathrm{id}` is preserved
   verbatim; only the bar's explication moved. Rejected: keeping r1 wording with a footnote - false as
   written.
3. **Parity clause AND record convention both stated** (line 5) - the review allowed either; stating both
   is stronger and ties the corrected orbit to record L361 explicitly.
4. **Band reflection on the positive half-line** (defect support side), global identity outside, any fixed
   0 < c < d: matches the review's suggested globally defined version; rejected global odd extensions of
   the sigma power-map (they alter involutivity at sigma = 0 / negative side without any defect-side need).
5. **F7 sentence kept neutral** ("Locality is a condition on the data-level operator W ... not on the
   extension operator U=WU_0") rather than asserting U0 violates sigma-locality inside the payload: the
   payload only needs the scope statement; the positive non-locality fact is derivable but adding it would
   enlarge the payload claim set beyond the review's request. Reason recorded in the F7 disposition.
6. **k-reflection modelled as k -> 2-k on {0,1,2}** (models k -> -k on {-1,0,1}) - exact involution inside
   the label set; the r1 k -> 1-k transposition retained only as the negative control (F5 teeth).
7. **u = sigma^(m+1) coordinate for the finite band model**: makes the reflection an exact permutation with
   exactly preserved uniform weights (the r1 nearest-round grid cannot preserve weights and was dropped) -
   same coordinate argument as the continuum measure proof, so the model is faithful to the claim.

## Milestone assessment

Routine. No milestone trigger: r2 integrates the gatekeeper's required corrections into the same additive
paragraph; no critical-path step newly derived beyond the r1 edge result, and r1 was not integrated.

## Status-label recommendation

Derived from current sources (ch17 criterion at full-GR/matrix-derived scope: A, B, C, D1, E, F, G-derived,
N; ledger snapshot read this session): Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL
(verbatim, untouched); no other problem's status, priority or completion label is touched by this package;
no label change is proposed.

## Author decision needed

None.

## Remaining open step

To close the ORIGINAL edge question beyond what is given: a criterion that distinguishes a point of the
residual even-phase orbit (or proves none can within the named criterion class), and a matrix-side verdict
on whether the label space (circle label, s, y, sigma) refines - the latter would re-force the commutant
computation, which is stated as the conditionality. To close Problem A: the general matrix-to-modular map,
untouched by this package. Avenues after this package, carrying the review-r1 ranking: (1) modular/state-
compatibility criteria on the residual orbit (`A.map.rank4-relax-h3-criteria`, item-155 avenue 2); (2)
matrix-side refinement of the label space; (3) tau-covariance relaxations; (4) finite-measure-distance
backgrounds; (5) k-parity structure of the even-phase orbit. Positive-derivation-first: (1) and (2) have
positive success criteria (a cut, or a recomputed commutant/orbit); (5) is structural support.

## Special instructions for the gatekeeper

- Scope of r2: ONLY the F1-F7 corrections at payload lines {2,3,4,5,6,8,14,15}; `diff_record_r1_r2.py`
  proves the byte delta is confined there and each authorized line actually changed; if you find any
  payload content beyond the review's "Corrected snippet" semantics plus the derivations cited above, flag
  it.
- Re-derive, do not trust the script: (a) J = C_-U0 = conjugation on flip-basis data and its phi-mode form;
  (b) W in R iff W Wbar = I with bar = J W J (note antilinearity - the naive linear predicate W J M W = J M
  is WRONG for complex W and was r1's numerical modeling bug, fixed and cross-validated); (c) the parity
  criterion both directions; (d) the band reflection's a.e. involutivity and |sigma|^m dsigma preservation
  (u = sigma^{m+1} coordinate is the one-line reason); (e) F2 exponent lambda - 2n - 4 = -n - 3 and the two
  end behaviours; (f) rank-nullity commutant count with four labels.
- Must NOT be asserted: closure of Problem A or any critical-path problem; selection of a residual-orbit
  point; locality of U = W U0 (F7 is a non-assertion); any claim about c, d being record-defined constants;
  any matrix-model input; fundamental spacetime.
- r1's T1 sentence "every diagonal phase is in R for ANY real theta (any parity)" must be treated as
  superseded BY THE PARITY CRITERION, not silently kept: check `C-generic-phase-not-in-R` fires (it is the
  control proving the over-inclusive reading false) and that `B-plain-axis-all-phases-in-R` is read as the
  Pi = id special case only.
- Cert was produced on a copy outside the repository; the live `chapters/` tree was never written
  (pin re-confirmed after cert). Digest not relied on. Build not run inside the repository.
- Hygiene: payload ASCII, no BOM, zero `\ref`/`\cite`/`\label`, no status tokens, no withdrawn forms
  (`W#`, `CWC`, "even in", `WWW`), no "sheet index" (F1), no "puncture" (F2); guards `ban-sheets-index` and
  `ban-puncture` are new this round with injected controls; `ban-even-in` applies to the payload only (the
  live appH legitimately contains "even in" - do not expect 0 in PRE).

## Artifact hashes (folder, this round)

See pins table above; r1 artifacts remain at their pinned bytes (PIN-OK x4). No files outside
`proposals/156-a-full-reality-class-selection/` were created or modified.
