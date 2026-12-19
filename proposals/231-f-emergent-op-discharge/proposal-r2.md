# Proposal 231-f-emergent-op-discharge, round 2

## Round 2 revisions (response to review-r1)

Word-only corrections per `review-r1.md` (ACCEPT WITH REQUIRED REVISIONS);
no new physics, no extra assumptions, no change to any claim or conclusion -
the Theorem and all four per-relaxation verdicts stand unchanged.
`proposal-r1.md` is preserved byte-unchanged for the gatekeeper's diff; this
file is that copy with the following edits, applying the review's
"Corrected snippet" text word-for-word with only math-notation markup
adapted to this document's conventions (`\(...\)`, backticks,
`\mathcal C_B`).

- **F1 (MAJOR) - applied at 2 locations** (the review names "Sec 5.3 /
  Prop 1 display, Result item 2"): the Sec 5.3 Prop 1 statement and Result
  item 2 now carry the corrected polynomial-form statement (every
  world-tensor structure in the symbol is a product of `g^{(0)}` (and
  `\delta`); equivalently the symbol is a polynomial in
  `g^{(0)\mu\nu}p_\mu p_\nu` with coefficients built from scaffold
  curvature invariants and grammar scalars; for the given second-order
  kinetic term the degree-2 part is `Z(x)g^{(0)\mu\nu}p_\mu
  p_\nu+O(p)`; operators generated at higher loop order contribute
  higher-degree parts of the same polynomial form; no world-tensor
  structure beyond products of `g^{(0)}` (and `\delta`) occurs at any
  derivative order). The overstated degree-2 display "at top derivative
  order" is gone from both locations.
- **F2 (MAJOR) - applied at 3 locations.** (a) "Proposed changes"
  rationale (a): the false containment/subset rationale ("linear
  composite-metric fluctuations under (C5)") replaced by the
  compatibility-by-definitional-boundary statement (the displayed
  scaffold/regulator/gauge-fixing/vacuum hypotheses specialise (C3)/(C6)/
  (C4); the fourth hypothesis - a composite-metric fluctuation that is a
  fixed linear function of the components of `\Phi` - is not a C_B clause,
  because it presupposes the identification-level definition of the
  composite metric, which lies outside the grammar (C7; verdict (iv));
  the displayed class is therefore C_B plus that identification plus a
  linearity restriction, not a literal subset; no contradiction arises:
  the displayed curvature claim is a statement about generated operators
  and is subsumed by the Theorem, and the identification is
  assumption-level in both settings). (b) Result item 3: "This
  generalizes the displayed no-go (...) to the full relaxation class"
  replaced by "This extends the displayed no-go's conclusion about
  generated operators beyond the hypotheses its displayed proof uses
  (...)" (snippet verbatim, plus the displayed-paragraph pointer appH
  L5077-5098 retained from the r1 sentence as a second citation in the
  same parenthesis - meaning-preserving). (c) Consistency extension
  beyond the two locations the review names: the "Special instructions"
  re-check bullet "**The containment claim**" repeated the subset
  claim that review F2 retracts, and is rewritten in the corrected
  compatibility framing;
  flagged for gatekeeper confirmation.
- **F5 (MINOR) - applied.** Sec 5.2 Lemma 1 statement: after "World
  indices are contracted pairwise only through `g^{(0)}` or `\delta`",
  added the density-construction clause (constructions from
  `\sqrt{-g^{(0)}}` and `\epsilon^{\mu\nu\rho\sigma}`, e.g. theta-type
  terms, are likewise grammar-clean scaffold data and carry no tie).
- **F3 (MINOR, script) - applied.** `verify231_r1.py`: the verbatim
  duplicate Check A block (prior-version lines 212-287; the second
  identical definition shadowed the first - dead code, output
  unaffected) removed, round-2 header note added, `__pycache__` residue
  deleted. Pre-dedup bytes preserved as `verify231_r1_prededup.py.bak`
  (sha1 `15b6dbbf...`); new script sha1 `f2b3ca0b...`. Fresh re-run:
  `ALL CHECKS PASS (47 pass / 0 fail)`, 13/13 controls FIRED, exit 0, and
  the captured output is byte-identical to the round-1 output (sha1
  `b51495a8...` unchanged) - mechanical confirmation that the removed
  block was dead code.
- **F4 - no action (per dispatch).** Orchestrator note about the scout
  report (Problems A/B conflation in `reports/sme-scout-20261215-1733.md`);
  not a defect of this package; `reports/` not edited.

No status/priority/completion label changes; none proposed. Disposition
remains RECORD-ONLY (no payload, no `chapters/` edit); sub-step (a)
remains consumed manuscript content, not re-proposed.

## Result

**A bounded structural no-go for the discharge of Assumption `ass:emergent-op`
(`chapters/ch08-heat-kernel.tex` L287-294) from the Presentation-B microscopic
action as written, plus per-relaxation verdicts on the four relaxations the
manuscript itself names (`chapters/appH-microscopic-proofs.tex` L5069-5075).**
This is a synthesis/record package (RECORD-ONLY, no payload): no `chapters/`
edit is proposed. The displayed conditional paragraph (appH L5077-5098) stays
correct; the package generalizes it, it does not correct it. Sub-step (a) - the
conditional composite-metric coefficient dichotomy at appH L4965-4979 - is
already manuscript content and is consumed, not re-proposed.

Three results, each classified in "Claim classification":

1. **Slot-grammar closure (Lemma 1; established derivation).** The contraction
   grammar of `eq:Smicro` (ch03 L220-228) + `eq:V` (ch03 L240-245) +
   `eq:D-both` (ch10 L62-67) has world slots built from `g^{(0)}` only and
   matrix/tangent slots built from `Tr`, `\delta` and matrix-valued fields only.
   No grammar object plays the role of a coframe `e^A{}_\mu`
   (`def:composite-metric`, ch04 L156; `eq:vev-is-frame`, ch04 L90-96): the spin
   connection `\omega_\mu{}^B{}_A` carries mixed indices but is "an independent
   gauge field" with unspecified operator (ch10 L68-69, `ass:local-lorentz`;
   appH L4592-4593) and cannot build a metric. The grammar is closed under
   products and contractions, so at every order of the formal perturbation
   series every local structure of the effective action has all world indices
   contracted pairwise through `g^{(0)}`, and no term carries a world-tangent
   tie object.

2. **Conformally scaffold principal symbol (Prop 1; established derivation
   inside the class; tree level machine-checked exactly).** For any action in
   the class - arbitrary smooth profiles, arbitrary background connections
   (`\bar A_\mu,\bar\omega_\mu`), arbitrary fixed scaffold (flat or curved),
   arbitrary field redefinitions with scaffold-built coefficients - every
   world-tensor structure in the symbol of the `\Phi`-fluctuation 1PI
   two-point function is a product of `g^{(0)}` (and `\delta`): the symbol
   is a polynomial in `g^{(0)\mu\nu}p_\mu p_\nu` with coefficients built
   from scaffold curvature invariants and grammar scalars, and for the
   given second-order kinetic term its degree-2 part is

   `\sigma_2(x,p) = Z(x)\,g^{(0)\mu\nu}p_\mu p_\nu + O(p),`

   with `Z` a scalar built only from `Tr`/`\delta` structures and background
   data ("conformally scaffold"); operators generated at higher loop order
   contribute higher-degree parts of the same polynomial form. Tree level
   is exact rational algebra
   (Check B, 24 random configurations); loop order and vertex count are covered
   by induction from Lemma 1 (loop integrations cannot create world tensors
   beyond `g^{(0)}` products); the one-loop `\Phi`-`\Phi` divergent structure is
   the manuscript's own displayed computation (appH L4965-4973, L4981-4982:
   scaffold one-loop `(∂σ)^2` has no `\LUV^2` or `\ln\LUV` piece) plus the
   item-230 FP/measure/ghost result (zero `(∂σ)^2` content in that sector).
3. **Theorem (bounded structural no-go; established derivation given Lemma 1
   and Prop 1, with displayed one-loop support).** No element of the class
   discharges `ass:emergent-op`: within the class the quantum effective action
   never generates a fluctuation operator of the form `eq:O-eta` (ch08 L62-66)
   whose metric argument is a composite metric tied by a coframe built from
   `\Phi`; and the `\LUV^2`/`\ln\LUV` divergent structures involve the curvature
   of `g^{(0)}` only, never that of the composite metric. This extends the
   displayed no-go's conclusion about generated operators beyond the
   hypotheses its displayed proof uses (flat scaffold, rotation-preserving
   regulator/gauge fixing, rotation-invariant vacuum, linear
   composite-metric fluctuation; appH L5066-5069; displayed paragraph appH
   L5077-5098): the grammar argument never uses flatness, rotation
   invariance, or linearity, and the displayed proof's
   composite-metric-fluctuation hypothesis is not inherited into
   `\mathcal C_B`, which does not define a composite metric at all. It
   gives verdicts on its four named relaxations (appH L5070-5075): **(ii)** non-rotation-invariant background - CLOSED as a
   discharge route (the grammar argument is background-agnostic); **(iii)**
   curved scaffold - CLOSED (the symbol/heat-kernel argument is
   curvature-agnostic: scaffold-built operators carry `R[g^{(0)}]`, never
   `R[g_composite]`); **(iv)** non-linear composite metric - CLOSED as a
   discharge route (redefinitions with scaffold-built coefficients preserve the
   conformal symbol class; a redefinition with composite-metric coefficients
   would insert the tie and presuppose the assumption); **(i)** a
   `\Theta`-built kinetic metric/regulator in Presentation A
   (`rem:ch3-varying-theta`) - the ONLY live positive route, but gated: its
   operator side is already displayed (appH L5120-5178) and the remaining gap is
   the coframe identification appH L5152-5155 ("This identification is not
   derived"), which is `ass:dictionary` content, i.e. Problem A (ch17 L674-676:
   "A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is
   DERIVED only after Problem A is").

This is a bounded no-go, not closure. Problem F remains OPEN with its named
missing step intact: "the missing step of Problem~F includes discharging
Assumption~\ref{ass:emergent-op}, or replacing it by another derived ingredient"
(appH L5092-5095). The package's positive content is the exact hypothesis class,
the closure of routes (ii)-(iv), the gating analysis of route (i), and the
transfer of these findings to the upstream gate A.

## Target and status

**Problem F** (problem-ledger appendix, `chapters/appH-microscopic-proofs.tex`
L4552-4600). Exact current status, quoted from the ledger label (appH
L4555-4559): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME
CONDITIONAL. Reduced-scope result: treating `G_eff` as an input leaves F OPEN
and does not satisfy the matrix-derived criterion." So: PROGRAMME-CONDITIONAL,
not DERIVED.

**Original target.** Chapter 17 completion criterion, item 6 (ch17 L723-725):
"Problem~F has `A,B,C` and the sign/scheme dependence of `G_eff` computed from
the specified operators; `G_eff` is not an input." The ledger's named missing
step (appH L4565-4572): "Specify the gauge-fixed fluctuation, Goldstone,
diffeomorphism-ghost, and local-Lorentz-ghost operators and weights;
per-sector proper-time limits; massive threshold functions if masses are
resummed; the continuation; and the finite-counterterm scheme. Then evaluate
the weighted `a_1` and curvature-linear `a_2` contributions in that scheme."
The displayed conditional paragraph adds the discharge clause as part of the
missing step (appH L5092-5095), and ch08
`rem:ch8-scaffold-vs-emergent` L313-314 states: "Discharging
Assumption~\ref{ass:emergent-op} is part of Problem~F."

**This package's edge.** Sub-step (b) only: the `ass:emergent-op` discharge.
Sub-step (a) (the composite-metric coefficient dichotomy, appH L4965-4979) is
already manuscript content; per the dispatch caveat it is consumed as displayed
(its arithmetic re-checked as manuscript-content verification in Check E) and
NOT re-proposed as a derivation.

**Dependencies and gating (re-derived this session from ch17 + ledger, frontier
treated as pointer only).** Critical-path set at the current full-GR /
matrix-derived scope: A, B, C, D1, E, F, G-derived, N (ch17 L696-735 plus the
ledger labels); this matches the set stated in CLAUDE.md - no discrepancy.
Recommended order (ch17 L650-669): D1, C, F, N, B, G. Problems A and E are not
in the sequence: "Each removes a premise ... so either may be attacked at any
point. A derivation of B or F that still invokes Assumption~\ref{ass:dictionary}
is DERIVED only after Problem~A is." (ch17 L671-676). Consequences: (1) the
discharge sub-step (b) can be attacked without A being solved first - A gates
the STATUS label of any dictionary-invoking derivation, not the attack; (2) any
discharge that routes through Presentation A's `\Theta` tie inherits the A gate;
(3) D1 is first in the recommended order and its item names "the `\omega,A_\mu,B`
and ghost operators needed by Problem~F" (ch17 L653-656), so F's operator-
specification half of the missing step consumes D1 output - this is an
order/premise dependency on the operator side, not on the tie/discharge side
(the tie question is settled by Lemma 1 independently of D1, as recorded below).
Frontier pointer: edge `F.discharge-emergent-op-substep-b` (chain-5 head,
avenue R10.1), per JOURNAL pin block - pointer with src, never authority.

## Source reading

**Digest + targeted reads.** The compact digest was CURRENT at dispatch (tree
hash `bb00f6f9d7c87c84`, dirty-chapters: no, head `2424c83e`) and is used for
navigation only; file pins were re-hashed directly in the prior run of this
item (appH sha1 `969868f3808857c3351b1ffa0e6d761311bc0b44`, 1,353,883 B, 6778
lines - unchanged; ch17 `76e2d8bf`; ledger.md `380d3c72`; ch03 `97f4fd9c`;
ch05 `eec25107`; ch08 `0bfbb4c6`) and the quoted lines below were re-read
verbatim this session, so the quotes do not depend on pin age.

Read verbatim this session: appH L3767-3793 (linearised-diffeomorphism
paragraph; covariant-completion structural option L3788-3792), L4552-4600
(Problem F ledger entry in full), L4962-4983 (sub-step-(a) coefficient
dichotomy), L5055-5104 (the displayed no-go paragraph end, the four named
relaxations, the conditional paragraph, the start of the Poisson-limit block),
L5104-5183 (Poisson-limit operators: scalar sector, frame, connection sector);
ch03 L218-247 (`eq:Smicro`, tangent-index remark, `eq:V`); ch04 L86-99
(`eq:vev-is-frame`, Repair II); ch08 L52-76 (`eq:split-loop`, `eq:O-eta`) and
L283-317 (`ass:emergent-op`, `rem:ch8-scaffold-vs-emergent`); ch10 L52-69
(`ass:local-lorentz`, `eq:D-both`); ch17 L640-689 (recommended order, A/E
clause) and L693-738 (completion criterion, DERIVED definition, item 6);
MILESTONE.md in full (51 lines); item-230 proposal headline (L1-40); this
item's JOURNAL.md in full (prior-run source log and pins - trusted per
dispatch).

Label existence verified by search this session: `eq:D-both` (ch10 L62),
`def:composite-metric` (ch04 L156), `eq:Geff-structure` (ch08 L223),
`eq:Z-sigma` (ch17 L246), `rem:ch3-varying-theta` (ch03 L601). Labels quoted
from passages read verbatim above: `eq:Smicro`, `eq:V`, `eq:O-eta`,
`ass:emergent-op`, `ass:aux-metric`, `ass:local-lorentz`, `ass:frame-lock`,
`ass:dictionary`, `ass:locked-block`, `thm:Geff`, `thm:mT`, `eq:W-expand`,
`eq:repairII-trace`, `eq:vev-is-frame`, `eq:Smatrix`, `sec:status-F`,
`sec:status-D`, `sec:ch17-order`, `sec:ch17-done`.

Consumed as recorded in the JOURNAL source log, NOT re-read this session (no
claim below depends on their exact wording beyond what the journal records):
ch03 `eq:Phi-transform` L279-289; ch08 `thm:Geff` body L186-217; appH
compact-U(4) block L4809-4843; FP-determinant paragraph L3691-3742;
diffeo-symmetry paragraph L3744-3765; `reports/sme-scout-20261215-1733.md`
(triage only: its routes target Problem B clause-1, its Task 4 records "no
route reaches the Missing step" for A, and nothing in it names a tie
mechanism - the gatekeeper may re-check this triage). No file was unreadable.

## Research and reasoning

### 5.1 The class \(\mathcal C_B\) (exact hypothesis class of the no-go)

\(\mathcal C_B\) is the class of actions and completions obtained as follows.
Every clause is a hypothesis of the Theorem below; the no-go must not be read
outside this list.

- **(C1) Core action.** \(S_{\mathrm{micro}}\) of `eq:Smicro` (ch03 L220-228),
  \[
    S_{\mathrm{micro}}[\Phi,A]
    =\int\mathrm{d}^4x\,\sqrt{-g^{(0)}}\,
     \mathrm{Tr}\Bigl(
      -\,g^{(0)\mu\nu}(D_\mu\Phi)^\dagger D_\nu\Phi
       -V(\Phi^\dagger\Phi)
     \Bigr),
    \]
  with \(D\) given by `eq:D-both` (ch10 L62-67),
  \(\mathcal D_\mu\Phi^I{}_A=\partial_\mu\Phi^I{}_A
   -i(A_\mu)^I{}_J\Phi^J{}_A+\omega_\mu{}^B{}_A\Phi^I{}_B\), and background
  connections \(\bar A_\mu,\bar\omega_\mu\) arbitrary (any values, any gauge;
  invariance under scaffold rotations NOT required).
- **(C2) Potential.** `eq:V` (ch03 L240-245), or any polynomial in
  \(\mathrm{Tr}[(\Phi^\dagger\Phi)^k]\) - grammar-preserving. The displayed
  computations consume `eq:V`.
- **(C3) Scaffold.** \(g^{(0)}_{\mu\nu}\) fixed and non-dynamical
  (`ass:aux-metric`; appH L4961-4963), arbitrary signature, flat OR curved.
  The scaffold is never varied.
- **(C4) Profiles.** Arbitrary smooth matrix profiles \(\bar\Phi(x)\):
  arbitrary vacua (rotation-invariant or not), arbitrary gauges.
- **(C5) Redefinitions.** Arbitrary fluctuation field redefinitions
  \(\Phi=F(\bar\Phi+\eta)\) with \(F\) built from grammar objects only
  (\(\bar\Phi\), \(g^{(0)}\), \(\bar A\), \(\bar\omega\), `Tr`/`\delta`
  structures, products and contractions thereof).
- **(C6) Quantization.** Formal perturbation series (tree + loops), with
  gauge fixing and ghosts added from grammar objects only (covariant gauge
  terms and ghost operators built from \(g^{(0)}\), \(D\), `Tr`), and the
  measure assumptions of the `thm:mT`/`thm:Geff` context. Matrix-integral
  measure effects beyond those recorded in item-230 are excluded.
- **(C7) Closure.** No term of \(S\), of the gauge fixing, of the ghosts, or
  of any redefinition contains \(\Theta\), a coframe \(e\), a composite
  metric \(g\), a tangent-frame slot \(\eta_{AB}\), or a varied scaffold.

**Non-extension list** (what the no-go does NOT assert): actions of
Presentation A (`eq:Smatrix`, Moyal/\(\Theta\) objects); any action containing
a frame, coframe, \(\Theta\) or composite-metric object (these presuppose the
tie); varied scaffolds (violating `ass:aux-metric`); non-perturbative effects,
measure anomalies, finite-matrix/lattice effects; hypothetical completed D1
sectors whose operators are unspecified today (`ass:local-lorentz`, ch10
L68-69: "\(\omega_\mu{}^{AB}\) is, at this stage, an independent gauge field";
appH L4592-4593: "its operator is unspecified"). The "every order" claim is
inside the formal perturbation series under (C6)-(C7) and is machine-checked
at tree level only (Check B); the induction is a slot argument (Sec. 5.3).

### 5.2 Lemma 1 (slot-grammar closure)

**Setup.** Two index families occur in \(\mathcal C_B\): world indices
(\(\mu,\nu,\dots\), acted on by \(g^{(0)}_{\mu\nu}\), \(g^{(0)\mu\nu}\),
\(\delta^\mu_\nu\), \(\partial_\mu\), \(D_\mu\)) and matrix/tangent indices
(\(I,J\), \(A,B\), acted on by `Tr`, \(\delta^A_B\), and the matrix-valued
fields \(\Phi,\bar A_\mu,\bar\omega_\mu\)). The tangent-index remark of ch03
L229-232 is exact: "Tangent indices on \(\Phi\) are contracted through the
potential and through the identification of \(A\) with a frame index after
condensation; they are not traced in the same sum." The composite metric
requires the tie object itself: `def:composite-metric` (ch04 L155-166),
\[
  g_{\mu\nu}(x)\equiv\eta_{AB}\,e^A_\mu(x)\,e^B_\nu(x)
  \qquad(\texttt{eq:g-from-e}),
  \]
"Given a non-degenerate frame \(e^A_\mu\), taken from Repair~II,
`eq:vev-is-frame` (ch04 L90-96: \(e^A_\mu\equiv v^{-1}
\langle\Phi^{A}{}_\mu\rangle\) "after the internal and tangent bases have been
identified"), or supplied separately as an assumption
(`ass:nondeg`)."

**Lemma 1 (established derivation).** In \(\mathcal C_B\), every local term of
the Lagrangian at every order of the formal series is a sum of products of:
(i) world tensors built from \(g^{(0)}\), \(g^{(0)-1}\), \(\delta\) and their
covariant derivatives (hence \(R[g^{(0)}]\), \(\mathrm{Riem}[g^{(0)}]\) and
contractions); (ii) matrix/tangent structures (`Tr`, \(\delta^A_B\), matrix
products of \(\Phi,\bar A,\bar\omega\) and their \(D\)-derivatives); (iii)
scalar profile functions of (i)-(ii). World indices are contracted pairwise
only through \(g^{(0)}\) or \(\delta\) (density constructions built from
\(\sqrt{-g^{(0)}}\) and the Levi-Civita tensor \(\epsilon^{\mu\nu\rho\sigma}\),
e.g. theta-type terms, are likewise grammar-clean scaffold data and carry no
tie); no term contains a coframe \(e^A_\mu\)
or any object whose product builds \(g_{\mu\nu}\) of `eq:g-from-e`.

**Proof (induction on term construction).** The slot sets are closed under
products and contractions: contracting a world index of one grammar object
with a world index of another uses \(g^{(0)}\) or \(\delta\) and returns a
grammar object; likewise for matrix/tangent slots via `Tr`/`\delta`. The
tree-level core has 13 terms (9 kinetic, from the \(3\times3\) expansion of
\((D_\mu\Phi)^\dagger D_\nu\Phi\) with \(D_\mu\Phi=\partial_\mu\Phi-iA_\mu\Phi+
\omega_\mu\Phi\); 4 potential, from \(\mathrm{Tr}[(\Phi^\dagger\Phi-v^2
\mathbb I)^2]\)); every one carries exactly one \(g^{(0)\mu\nu}\) (kinetic) or
no world tensor (potential), one `Tr`, and no forbidden object - this term
list is machine-audited (Check A, complete finite term list, 4 positive
controls). The Gaussian measure is flat in the matrix components (no metric
slot). The propagator is the inverse of the quadratic form, a grammar object
by the same slot counting; each vertex inherits one \(g^{(0)}\) per derivative
pair; a loop integration contracts the remaining world indices through
propagators and vertices, all of which carry world indices only through
\(g^{(0)}\). Gauge fixing and ghosts are added by (C6) from grammar objects,
so the induction extends to them. Hence no term at any order contains an
object of type (i)-(iii) outside the grammar, in particular no coframe.
\(\square\)

**The \(\omega\) nuance (why a mixed-index object is not a tie).** The only
grammar objects with mixed indices are \(\bar\omega_\mu{}^B{}_A\) (one world,
two tangent) and \(\bar A_\mu{}^I{}_J\) (one world, two matrix). These are
connections: they parallel-transport tangent/matrix indices but do not
identify tangent indices with world indices metrically. A tie is a coframe
\(e^A_\mu\) with \(g_{\mu\nu}=\eta_{AB}e^A_\mu e^B_\nu\) (`eq:g-from-e`), and
within \(\mathcal C_B\) the spin connection is not determined by any coframe
(ch10 L68-69: "an independent gauge field"; appH L4592-4593: "its operator is
unspecified (`ass:local-lorentz`)"). The identification of internal with
tangent bases that `eq:vev-is-frame` presupposes is an assumption-level
input, not a grammar object; deriving it is Problem A / D1 content, exactly
where the manuscript places it. The Lemma is therefore consistent with - not
in tension with - the displayed programme.

### 5.3 Proposition 1 (conformally scaffold principal symbol)

**Statement.** For any \(S\in\mathcal C_B\), any background satisfying (C3)-
(C4), any redefinition satisfying (C5), and any order of the formal series
under (C6), every world-tensor structure in the symbol of the 1PI two-point
function of the fluctuation is a product of \(g^{(0)}\) (and \(\delta\)):
equivalently, the symbol is a polynomial in \(g^{(0)\mu\nu}p_\mu p_\nu\)
with coefficients built from scaffold curvature invariants and grammar
scalars (`Tr`/`\delta` structures and background data). For the given
second-order kinetic term, the degree-2 part of the symbol is
\(Z(x)\,g^{(0)\mu\nu}p_\mu p_\nu+O(p)\); operators generated at higher loop
order contribute higher-degree parts of the same polynomial form. No
world-tensor structure beyond products of \(g^{(0)}\) (and \(\delta\))
occurs at any derivative order.

**Tree-level mechanism (exact, machine-checked).** At a point, for a fluctuation
with momentum \(p\), the covariant momentum is \(M_\mu=-ip_\mu\mathbb
1+B_\mu\), \(B_\mu=-i\bar A_\mu+\bar\omega_\mu\) (matrix-valued, degree 0 in
\(p\)). The kinetic quadratic form
\(Q(p)=g^{(0)\mu\nu}\,\mathrm{Tr}\,[\eta^\dagger M_\mu^\dagger M_\nu\eta]\)
expands as
\(Q(p)=g^{(0)\mu\nu}p_\mu p_\nu\,\mathrm{Tr}(\eta^\dagger\eta)
+ip_\mu g^{(0)\mu\nu}\mathrm{Tr}[\eta^\dagger(B_\nu-B_\nu^\dagger)\eta]
+g^{(0)\mu\nu}\mathrm{Tr}[\eta^\dagger B_\mu^\dagger B_\nu\eta]\)
(the two linear terms combined by relabelling with the symmetry of
\(g^{(0)}\)); the top-degree part of \(Q\) (degree 2 in \(p\)) is \(g^{(0)\mu\nu}p_\mu p_\nu\,\mathrm{Tr}(\eta^\dagger
\eta)\): independent of the connections, of the profile, and of the gauge, and
proportional to \(g^{(0)}\) alone. Check B verifies this polynomial identity by
exact rational arithmetic in 24 random configurations (dims \(2\times2\) and
\(4\times4\); Euclidean, Lorentzian and random-symmetric \(g^{(0)}\); random
Gaussian-rational \(\bar A,\bar\omega,\eta\)), plus invariance of the
top-degree part under re-randomized connections, and 3 positive controls. Potential and redefinition terms carry at most two
derivatives (C2, C5), so they dress \(Z\) and lower coefficients without
touching the world structure.

**All orders (induction; the honest weak point).** By Lemma 1, every diagram's
world structure is a chain of \(g^{(0)}\)-carried propagators and vertices;
contracting all loop indices with those structures yields, at top order in the
external momentum, \(Z\,g^{(0)\mu\nu}p_\mu p_\nu\) with \(Z\) receiving loop
corrections that remain grammar scalars. The one-loop divergent part of a
Laplace-type grammar-built operator \(\mathcal O=-(g^{(0)\mu\nu}D_\mu D_\nu+
E)\) is governed by the standard heat-kernel coefficients \(a_1,a_2\), whose
curvature content is \(R[g^{(0)}]\) and scaffold-connection data (Gilkey-type
identities; consumed as manuscript context through `thm:Geff` and the displayed
computations appH L4965-4973 and L4981-4982 - "The \((\partial\sigma)^2\) term
of the scaffold one-loop action has no \(\LUV^2\) or \(\ln\LUV\) piece" - plus
the item-230 result that the FP/measure/ghost sector adds zero \((\partial
\sigma)^2\) content). Classification: the induction is an established slot
argument given (C6)-(C7), machine-checked at tree level only; the gatekeeper
should stress-test whether any (C6)-legal gauge-fixing/ghost completion could
seed a non-\(g^{(0)}\) world structure (the displayed FP operator of item-230
is site-local and \(A_\mu\)-blind, so no).

### 5.4 Theorem (bounded structural no-go) and its definitional boundary

**Theorem.** No \(S\in\mathcal C_B\), at any order of its formal series,
generates a fluctuation operator satisfying `ass:emergent-op` (ch08 L287-294):
an operator of the form `eq:O-eta`, \(\mathcal O_\eta=-g^{\mu\nu}D_\mu D_\nu+
E[\langle\Phi\rangle,g]\) (ch08 L62-66), whose metric argument is the composite
metric of `def:composite-metric` with the endomorphism and curvature couplings
stated for each sector, and "not from the scaffold \(g^{(0)}_{\mu\nu}\)"
(ch08 L292-293). Consequently the \(\LUV^2\) and \(\ln\LUV\) divergent
structures of the effective action involve the curvature of \(g^{(0)}\) only,
never that of the composite metric.

**Proof.** An `ass:emergent-op` operator carries the composite metric's own
geometry - its Levi-Civita connection, its curvature couplings, its volume
element - as defining data, and that geometry is built from a coframe via
`eq:g-from-e`. By Prop 1 the principal symbol of every 1PI two-point function
in \(\mathcal C_B\) is conformally scaffold, and by Lemma 1 no coframe or
composite-metric object exists at any order; hence the geometric data of no
generated operator are those of a tied composite metric. The curvature
statement is the displayed one-loop computation (appH L5089-5092: the
one-loop \(\Phi\)-\(\Phi\) action "contributes to the \(\LUV^2\) and
\(\ln\LUV\) coefficients \(A\) and \(B\) ... only through the curvature of
\(g^{(0)}\), not through that of the composite metric"), now a class property
by Prop 1 + Lemma 1 at arbitrary scaffold curvature and arbitrary background.
\(\square\)

**Definitional boundary (must not be over-read).** On special backgrounds the
composite metric is conformally related to the scaffold: on a pure-trace
background over flat scaffold, \(g=(1+\sigma/v)^2\eta\) (`eq:repairII-trace`,
appH L4968), which is conformally flat. A scaffold-built operator with
profile-dependent conformal weight coefficients can then have the formal shape
of `eq:O-eta` on a conformally rescaled metric - exactly as the Poisson-limit
scalar operator does on \(G=\rho\,g_\rho\) (appH L5123-5127). The Theorem does
NOT assert that the two-point function cannot numerically resemble such an
operator on special backgrounds. It asserts that the geometric data entering
the operator construction are scaffold data, and that no operator whose
defining data are the tied composite geometry is generated. The manuscript's
own operational discriminator is the displayed coefficient test (sub-step (a),
appH L4965-4979): the scaffold-built operator gives \(\mathrm{tr}\,E(\sigma)=
16\lambda(v^2+4v\sigma+2\sigma^2)\), algebraic, with no \((\partial\sigma)^2\)
at \(\LUV^2\); the operator "built on \(g\) instead, as in
Assumption~\ref{ass:emergent-op}" gives the induced
\(-\mathcal N_0\LUV^2(\partial\sigma)^2/(32\pi^2v^2)\) with
\(1/(16\pi G_{\mathrm{eff}})=\mathcal N_0\LUV^2/(192\pi^2)\). This package
consumes that discriminator as manuscript content (Check E re-verifies only
its normalisation arithmetic: \(6/192=1/32\) exactly), and does not re-derive
it.

### 5.5 Per-relaxation verdicts (appH L5070-5075)

The displayed paragraph closes with four named relaxations: "a regulator or
kinetic metric built from \(\Theta^{\mu\nu}\) in Presentation~A (Remark
`rem:ch3-varying-theta`), a vacuum or background that is not invariant under
scaffold rotations, a curved scaffold, or a composite metric that is not a
fixed linear image of \(\Phi\) each relaxes one of these hypotheses and is not
covered." Verdicts, derivation-first ranking per the 2026-11-20 directive:

**(i) \(\Theta\)-built kinetic metric/regulator (Presentation A) - the ONLY
live positive route, gated on Problem A.** Presentation A supplies tie objects
outside \(\mathcal C_B\)'s grammar (C7 excludes them), and its Poisson-limit
operator side is already displayed: the scalar sector operator
\(\mathcal O_s=-\rho^{-1}\partial_\mu(\rho K^{\mu\nu}\partial_\nu\,\cdot\,)\)
"has the form~\eqref{eq:O-eta}, with \(D=\nabla+\omega\)" on \(G\), with
\(\sqrt{|G|}(\tfrac16R_G-E)=\tfrac16\rho\,R[g_\rho]\) pointwise and component
contribution \(-\tfrac{\LUV^2}{192\pi^2}\int\rho\,R[g_\rho]\); the connection
sector with ghosts contributes \(\tfrac26\rho R[g_\rho]+\rho^2X\); and the
frame map \(\Theta\mapsto G\) has rank six at the sample points tested, with
"no pure-gauge perturbation \(p_{(\mu}\xi_{\nu)}\) of \(G\) ... in its tangent
space" (appH L5120-5178). The remaining gap is the tie itself, quoted: "If
\(\langle\Phi\rangle/v\) of~\eqref{eq:vev-is-frame} were identified with this
coframe, the operator above would be that of Assumption~\ref{ass:emergent-op}
for the metric \(G\). This identification is not derived." (appH L5152-5155).
That identification is `ass:dictionary` content (Problem A), and ch17 L674-676
gates its use: a derivation of F invoking `ass:dictionary` is DERIVED only
after Problem A is. Verdict: positive-aimed (success = deriving the
identification), but upstream-gated; it cannot discharge F now, and this
package's Lemma 1 shows it cannot be shortcut from the Presentation-B side.

**(ii) Non-rotation-invariant vacuum/background - CLOSED as a discharge
route.** The displayed no-go holds "for a flat scaffold, a regulator and gauge fixing
that preserve scaffold rotations, a vacuum and background invariant under them,
and a composite-metric fluctuation that is a fixed linear function of the
components of \(\Phi\)" (appH L5066-5069); the grammar argument here
never uses rotation invariance: the slot audit (Check A) and the symbol
identity (Check B: the top-degree part is invariant under re-randomized
connections) hold for arbitrary backgrounds. Changing the vacuum changes profile
data, not the slot inventory; no coframe object is created. Residual effect of
(ii): it can change displayed numerical coefficients, which is irrelevant to
discharge.

**(iii) Curved scaffold - CLOSED as a discharge route.** The symbol argument
is curvature-agnostic: (C3) allows arbitrary \(g^{(0)}\), and heat-kernel
coefficients of grammar-built operators carry \(R[g^{(0)}]\),
\(\mathrm{Riem}[g^{(0)}]\) and scaffold-connection data only. A curved scaffold
changes which curvature the \(\LUV^2\) term multiplies, not which metric's
geometry the operator is built on. (ii)+(iii) jointly: the argument uses
neither flatness nor rotation invariance, so the combination is covered by the
same Lemma 1 + Prop 1.

**(iv) Non-linear composite metric - CLOSED as a discharge route.** Under
(C5), arbitrary redefinitions with scaffold-built coefficients preserve the
conformal symbol class (Prop 1): they dress \(Z\) and lower coefficients and
cannot introduce composite-metric world structure. A redefinition whose
coefficients are built from the composite metric or a coframe would already
require the tie - presupposing `ass:emergent-op`, not discharging it. Changing
`def:composite-metric` itself is a structural core change; see "Author
decision needed" (covariant-completion option, appH L3788-3792), not proposed
here.

### 5.6 Not-covered items and ranked avenues

**Not covered by the Theorem** (matching and extending the displayed
"Not covered here" list, appH L5095-5096):

- **Integration of the auxiliary \(A_\mu\).** Within the item-230 class this
  edge is closed there (FP operator site-local and \(A_\mu\)-blind; zero
  \((\partial\sigma)^2\) content). In general: `eq:Smicro` "displays no
  field-strength term for \(A_\mu\), and \(\omega_\mu\) does not appear in it;
  its operator is unspecified (Assumption `ass:local-lorentz`)" (appH
  L4591-4593). Since the grammar gives \(A_\mu\) no differential operator, its
  tree-level integration is algebraic - it produces no principal symbol and
  hence no new world geometry; a dynamical \(A_\mu\) sector would require
  operator specification (ch17 item 1, D1 output), i.e. lies outside
  \(\mathcal C_B\) as written.
- **Presentation A in general.** Open; this is route (i) above (gated on A).
- **Beyond the formal series / beyond (C6).** Recorded as a bounded limitation,
  not proposed: the "every order" claim is the slot induction of Sec. 5.3.

**Ranked avenues** (positive-aimed first, per the 2026-11-20 directive;
avenues whose only plausible outcome is the same no-go in a further named
class sit at the bottom and are NOT proposed as the next package):

1. **Problem A - the coframe identification** (appH L5152-5155, "not
   derived"). Positive-aimed: success would derive the tie that discharges
   `ass:emergent-op` for the route-(i) operators already built (appH
   L5120-5178). Transfer from this package: the no-go shows no in-grammar
   mechanism exists, so the identification cannot be shortcut from the
   Presentation-B side; the operator-construction half of route (i) is done.
   Known status: scout Task 4 records "no route reaches the Missing step" for
   A; frontier chain 4 parked (triage only).
2. **The "another derived ingredient" branch** (appH L5094-5095) **via
   Problem D1.** ch17 item 1 requires D1 to "derive local \(SO(3,1)\) from the
   matrix algebra and condensate, together with the existence and
   non-degeneracy of the locked frame" and to "specify the \(\omega,A_\mu,B\)
   and ghost operators needed by Problem~F" (ch17 L653-656; item 4 at L715-720
   requires the locked frame "derived, not assumed"). If D1's locked-frame
   derivation supplies the internal/tangent base identification without the
   full `ass:dictionary`, it could supply a tie object as a derived
   ingredient. OPEN ROUTING QUESTION: whether the locked frame is dictionary-
   independent; the Problem D1 ledger entry and `ass:frame-lock` body were not
   read this session and must be re-derived from appH before the next package.
3. **Record at bottom (same no-go, further classes; NOT proposed):**
   grammar-preserving higher-derivative completions of the kinetic term;
   other \(\mathrm{Tr}\)-polynomial potentials; extra matrix fields with
   grammar-clean couplings. Each yields the same conformally scaffold symbol
   by the same Lemma 1 + Prop 1 mechanism.

The covariant-completion structural option (appH L3788-3792: "A covariant
completion of the action may therefore be a necessary structural ingredient
for a diffeomorphism-invariant quadratic action") is recorded under "Author
decision needed" with a sketch only; it is not an avenue proposed here.

## Claim classification

1. **Lemma 1 (slot-grammar closure).** Established derivation (induction on
   term construction under C1-C7; the tree-level 13-term core is machine-audited
   in Check A with 4 positive controls).
2. **Prop 1, tree level.** Established derivation, machine-verified exactly
   (Check B, rational arithmetic, 24 configurations + controls).
3. **Prop 1, all orders.** Established derivation given (C6)-(C7) via the slot
   induction of Sec. 5.3; machine-checked at tree level only; flagged for
   gatekeeper stress-test.
4. **Displayed one-loop divergent structure** (scaffold `(∂σ)^2` has no
   `\LUV^2`/`\ln\LUV` piece; `\mathrm{tr}\,E(\sigma)` algebraic;
   `\LUV^2` curvature multiplies `R[g^{(0)}]`). Established manuscript
   computation (appH L4965-4973, L4981-4982; ch08 L298-304), consumed as
   displayed.
5. **Item-230 FP/measure/ghost result** (site-local, `A_\mu`-blind, zero
   `(∂σ)^2` content). Established (machine-checked in item 230), consumed as
   recorded there, including its reading-dependence (0 in the compact-U(n)
   reading, 1/2 of the slice value in the complexified reading).
6. **Theorem (bounded structural no-go).** Established derivation given
   1-3 and the definitional boundary of Sec. 5.4; NOT a closure of anything.
7. **Verdicts (ii), (iii), (iv) CLOSED as discharge routes.** Established
   derivations, bounded by `\mathcal C_B` exactly as stated (they close the
   routes, not Problem F).
8. **Verdict (i) (route live but gated).** Manuscript-displayed operator
   content (appH L5120-5178) = established manuscript content; the gating
   statement (ch17 L674-676) = established manuscript policy; "the only live
   positive route" = conditional on the current source state (no other tie
   mechanism is named anywhere in the sources read; scout triage agrees).
9. **D1 locked-frame-as-tie possibility (avenue 2).** Unresolved step: the
   Problem D1 ledger entry and `ass:frame-lock` body were not read this
   session; the routing question is open and flagged, not asserted.
10. **Sub-step-(a) normalisation arithmetic** (`6/192=1/32`, Check E).
    Established identity, trivial; the dichotomy itself is established
    manuscript content, consumed, not re-derived.
11. **"A covariant completion ... may therefore be a necessary structural
    ingredient for a diffeomorphism-invariant quadratic action"** (appH
    L3788-3790). Manuscript-displayed conditional statement, consumed as
    displayed; its necessity for Problem F or B is unresolved/conjectural.
12. **Literature.** No external citation is introduced by this package; every
    consumed result is manuscript-internal or derived here. The Gilkey-type
    heat-kernel facts are consumed as standard manuscript context via
    `thm:Geff`; they were not independently re-verified against primary
    literature this session (marked: not independently verified).

## Proposed changes

**No manuscript file is changed. Disposition: RECORD-ONLY, no payload.**
Rationale: (a) every displayed passage consumed above stays correct - the
displayed no-go's hypotheses on the scaffold, regulator, gauge fixing and
vacuum (flat scaffold; rotation-preserving regulator/gauge fixing;
rotation-invariant vacuum and background) are specialisations of
`\mathcal C_B` clauses (C3), (C6), (C4); its fourth hypothesis - a
composite-metric fluctuation that is a fixed linear function of the
components of `\Phi` (appH L5066-5069) - is not a `\mathcal C_B` clause,
because it presupposes the identification-level definition of the composite
metric, which lies outside the grammar (C7; verdict (iv)). The displayed
class is therefore `\mathcal C_B` plus that identification plus a linearity
restriction, not a literal subset of `\mathcal C_B`. No contradiction arises:
the displayed curvature claim (appH L5089-5092) is a statement about
generated operators and is subsumed by the Theorem's curvature statement,
and the identification is assumption-level in both settings (Sec. 5.4
definitional boundary); the
displayed diffeomorphism-invariance / Einstein--Hilbert / Fierz--Pauli
non-generation results are consumed as stated, not re-derived, and no stale
passage was found in the regions read; the displayed "Not covered here" list (appH
L5095-5096) remains accurate after this package; (b) the chain-5 region of
appH is densely worked and a near-duplicate conditional paragraph would
violate minimal-insertion discipline; (c) item-230 precedent (record +
routing).

On `ACCEPT`, the only actions are non-manuscript routing for the
orchestrator/integrator: attach this record to frontier edge
`F.discharge-emergent-op-substep-b`; mark sub-step (b) as "analysed: bounded
no-go + routing; F remains OPEN"; queue avenue 1 (Problem A identification)
and the avenue-2 verification (read the Problem D1 ledger entry and
`ass:frame-lock`, then decide whether the locked-frame derivation can supply
the tie) as the next positive-aimed packages. If the gatekeeper judges a
manuscript record nonetheless necessary, the minimal candidate insertion point
is immediately after appH L5098 (`Problems~B, C, D and~F remain open.` - end
of the displayed conditional paragraph, before the Poisson-limit paragraph at
L5100), as one scoped conditional paragraph; that would need its own payload,
anchors, kit guards and an out-of-repo compile certificate, and is NOT
proposed in this round.

## Verification scripts

Files in this folder (all inside the assigned proposal folder; nothing else
touched):

- `verify231_r1.py` (sha1 `f2b3ca0b0e40385b303efea415f1d6ab07d9e640`) - the
  verification script, DE-DUPLICATED this round (review F3): the verbatim
  duplicate of the Check A block (prior-version lines 212-287; the second
  identical definition shadowed the first - dead code, output unaffected)
  was removed and a round-2 header note added. Pre-dedup bytes preserved as
  `verify231_r1_prededup.py.bak` (sha1
  `15b6dbbf36cd506a9f62aa7d56807fde4acb7cd7`; supersession discipline). The
  round-1 revision had replaced the prior-run partial script (Check A only),
  which had an inverted positive-control polarity: its `expect_fail`
  recorded PASS exactly when the real audit did NOT fire, so controls
  A-CTRL1..4 reported FAIL precisely when the audit correctly caught each
  injected wrong term; the revision replaced it with `expect_fire` (control
  PASSES iff the real check fires on the injected wrong object) and
  implemented Checks B-E per the item plan. The partial script's original
  bytes are preserved as `verify231_r1_partial_orig.py.bak` (sha1
  `654c576dc8e7bcc42d0f34beecf988019f4abaa9`).
- `verify231_r1_output.txt` (sha1 `b51495a8acb0fe928af17c26c742d4cdf1238cbf`)
  - the captured green run, re-captured after the round-2 de-duplication.
  The fresh run's output is byte-identical to the round-1 run (same sha1):
  `ALL CHECKS PASS (47 pass / 0 fail)`, 13/13 controls FIRED, exit 0 -
  mechanical confirmation that the removed block was dead code.

What each check does (exact coverage; the script header repeats this):

- **A** - slot audit of the complete finite term list of `eq:Smicro`+`eq:V`
  (9 kinetic from the 3x3 `D`-expansion + 4 potential = 13 terms): world slots
  `{g0}` only, matrix slots `{Tr,delta}` only, no `eta_tangent`/`frame_e`/
  `composite_g`/`Theta` object, no free world indices. The audit is
  mechanical - the term list is the argument; the gatekeeper must re-read it
  against ch03 L220-228, L240-245 and ch10 L62-67. 4 positive controls.
- **B** - tree-level principal symbol, exact Gaussian-rational `Fraction`
  arithmetic: (i) top-degree part of `Q(p)` equals `g0(p,p) Tr(eta^dag eta)`;
  (ii) the full three-term identity `Q(p) = T + L + C` of Sec. 5.3; (iii)
  invariance of the top-degree part under re-randomized connections. 24
  configurations: dims 2x2 and 4x4; Euclidean, Lorentzian and random-symmetric
  `g0`; random Hermitian Gaussian-rational connections; arbitrary
  Gaussian-rational `eta`. NOT checked: the integration-by-parts step to the
  operator form (standard, stated in the script); any loop order (hand
  induction). 3 positive controls (doubled prediction, sign-flipped
  prediction, connection-dependent prediction with a provably nonzero offset).
- **C** - potential second variation at `Phi = vI + d`, `d = H + K`: `S = d +
  d^dag = 2H` exactly (the K-cancellation), `T2 = 4 Tr H^2`, `T3`/`T4`
  homogeneous cubic/quartic in `d` (so the constant and linear parts of `Tr
  M^2` vanish and `V^(2) = lambda v^2 Tr H^2`, K-independent - re-verification
  of the displayed appH L4579-4582, manuscript content). 3 configurations, 2
  positive controls.
- **D** - 4D Euclidean Ricci scalar of `g = Omega^2 delta` for general
  polynomial `Omega(x)` (2 samples, sympy, exact rational coefficients):
  `R = -6 Omega^{-3} Box Omega`; plus the appH L4968-4970 sigma-chain identity
  `sqrt(g) R = -6 Box(sigma)/v + 6 (partial sigma)^2/v^2 - 3 Box(sigma^2)/v^2`
  pointwise, the outer two terms being divergences, so `int sqrt(g) R = int
  6 (partial sigma)^2/v^2` mod total derivatives. 2 positive controls
  (curvature coefficient 6 replaced by 5 must fail).
- **E** - sub-step-(a) normalisation arithmetic only (manuscript-content
  verification, NOT a new derivation): `6/192 = 1/32` exactly, so the induced
  `(1/16piG_eff) * 6/v^2` coefficient equals the displayed
  `N0 LUV^2/(32 pi^2 v^2)` (appH L4975-4977) in magnitude, sign per the stated
  Euclidean-section convention. `tr E(sigma)` is consumed as displayed (appH
  L4972) and not re-derived. 2 positive controls.

**Reproduction pack.**

- Command (from the repository root or the proposal folder; Python 3.11.9,
  sympy 1.14.0, no network, deterministic via `random.seed(231)`):
  `cd proposals/231-f-emergent-op-discharge && python -I verify231_r1.py`
  (the `-I` flag isolates from stray path imports; the script needs only the
  stdlib plus sympy for Check D).
- Expected invariant output: final line
  `ALL CHECKS PASS (47 pass / 0 fail)` and exit code 0; every one of the 13
  `CTRL`/`expect_fire` lines must read `control: real check FIRED on injected
  wrong object`; `A2` must report `0 violations`; `B24` must report
  `24/24 configurations ran`; `D3` must PASS (exact zero of the expanded
  numerator). A run showing any `FAIL` line, any `DID NOT FIRE` control, or a
  count other than 47/0 means the script or the environment drifted - do not
  accept the mathematics on that run.
- Payload kit: NOT APPLICABLE - this is a RECORD-ONLY package with no
  manuscript payload, hence no PRE/INS/POST splice and no out-of-repo compile
  certificate. The 13 in-script positive controls above are this package's
  teeth; the kit guards have nothing to guard.

Symbolic output is a check, not a proof: Lemma 1's induction, Prop 1's
all-orders step, the definitional boundary of Sec. 5.4, and the routing claims
are mathematics the gatekeeper must re-derive; the script only certifies the
finite algebra quoted above.

## Decisions Taken

1. **Disposition RECORD-ONLY (no payload) - CONFIRMED.** Reasons: every
   displayed passage consumed stays correct; the chain-5 region of appH is
   densely worked and a near-duplicate conditional paragraph would violate
   minimal-insertion discipline; item-230 precedent (record + routing).
   Rejected alternative: a minimal scoped conditional paragraph after appH
   L5098 - kept on file as a fallback candidate that would need its own
   anchors, kit guards and out-of-repo compile certificate, but is not
   proposed in this round.
2. **"Every order" rigor level.** Chose the slot-induction statement with the
   honest weak point flagged (machine-checked at tree level only) rather than
   (a) restricting the Theorem to tree + one loop, which would understate what
   Lemma 1 gives, or (b) an unqualified all-orders theorem, which would
   overstate the machine evidence. The gatekeeper may stress-test the
   induction; if it fails, the fallback is (a) with the one-loop displayed
   support.
3. **Avenue ranking.** Route (i) (Problem A identification) ranked first as
   the highest-value positive-aimed avenue (it discharges the named missing
   step if it succeeds), with the cheapest positive-aimed next dispatch being
   the avenue-2 verification (read the Problem D1 ledger entry and
   `ass:frame-lock`, decide whether the locked-frame derivation is
   dictionary-independent). This ranking favours the infrared derivation over
   ch17's bare order preference because the journal's frontier/scout triage
   parks the A-side chain and scout Task 4 records no reaching route; it does
   not claim D1 is unimportant - ch17 still lists it first.
4. **Sub-step (a) consumed, not re-proposed** (dispatch caveat honored): the
   composite-metric coefficient dichotomy at appH L4965-4979 stays manuscript
   content; Check E re-verifies only its normalisation arithmetic.
5. **Verdict wording.** (ii)-(iv) are "CLOSED as a discharge route", never
   "closed": they may still alter displayed numerical coefficients, and the
   closure claim is bounded by `\mathcal C_B`.
6. **Script revision discipline.** The partial prior-run script was preserved
   byte-exact as `verify231_r1_partial_orig.py.bak` before the in-place
   revision; both sha1 hashes are recorded above (supersession-bytes memory).
7. **Round-2 corrections spliced verbatim (F1/F2/F5).** Applied the
   gatekeeper's Corrected-snippet text word-for-word, adapting only
   math-notation markup to this document's conventions. Two documented,
   meaning-preserving extensions: (i) Result item 3 keeps the
   displayed-paragraph pointer appH L5077-5098 that the r1 sentence
   carried, as a second citation inside the same parenthesis; (ii) the
   Result-item-2 and "Special instructions" instances of the F1/F2 claims
   were corrected alongside the locations the review names, because
   leaving them would keep the overstated display and the false subset
   claim in the record. Rejected alternatives: editing only the named
   locations (leaves stale contradictory text in the same record) and
   re-phrasing freely (deviates from the accepted snippet).
8. **F3 executed as in-place de-duplication with supersession bytes.** The
   pre-dedup script was preserved as `verify231_r1_prededup.py.bak` before
   overwriting `verify231_r1.py`; both sha1 hashes are recorded under
   "Verification scripts". The fresh re-run's output is byte-identical to
   the round-1 output (sha1 `b51495a8...` unchanged), which is the
   mechanical proof that the duplicate block was dead code; the 47/0 and
   13-control invariants are unaffected. `__pycache__` residue deleted.
9. **F4: no action.** Per dispatch, the scout-report Problems-A/B
   conflation is an orchestrator note outside this package; `reports/` was
   not touched.

## Milestone assessment

**Candidate: MILESTONE.md trigger 2** ("Establishes a new no-go result that
rules out a class of routes the manuscript currently keeps open"). The
manuscript explicitly keeps the four relaxations open ("each relaxes one of
these hypotheses and is not covered", appH L5070-5075); this package rules
out (ii), (iii), (iv) as discharge routes and gates (i), by a proof technique
(slot-grammar closure + symbol induction) that goes beyond the displayed
computation's hypotheses. Counter-consideration: MILESTONE.md L24-25 lists
"restatements with sharper scope" as routine; my assessment is that this is
more than a restatement because the hypothesis class is genuinely widened
(arbitrary scaffold curvature, arbitrary background/vacuum, arbitrary
redefinitions) and the curvature statement becomes a class property - but the
gatekeeper decides. NOT trigger 1 (no missing step is derived); NOT trigger 3
(no merged or accepted claim was found wrong - the two bugs found this round
were in this item's own partial script and draft text, both fixed); NOT
trigger 4 (no status/priority/classification change is proposed); trigger 5
would apply only if the covariant-completion structural option below were
pursued, which this package does not do.

**Round-2 update.** The gatekeeper resolved this candidate as NOT firing
(review-r1, "Milestone assessment"): the no-go's conclusion coincides with
the manuscript's own displayed observation and discharge clause, so the
new content is a class-precise formalisation plus per-relaxation routing
verdicts; the package is RECORD-ONLY (the manuscript record at appH
L5070-5075 is unchanged; nothing author-level moves); and the all-orders
step is machine-checked at tree level only. No milestone is claimed for
this round; the review notes trigger 2 would be revisited only if the
closure verdicts were later integrated into the manuscript or the
induction hardened into a full theorem with the F1 display corrected.

## Status-label recommendation

**No label changes; none proposed.** Problem F remains
`OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL` (appH L4555-4559, quoted
verbatim under "Target and status"). A bounded no-go that constrains routes
but derives no missing step is not closure (standing rule 3), and the ledger's
missing-step text stays accurate after this package.

Critical-path list re-derived this session from ch17 L696-735 (completion
criterion items 1-8) plus the ledger labels: **A, B, C, D1, E, F, G-derived,
N** - identical to the set stated in CLAUDE.md; **no discrepancy to report.**
Optional within stated scopes: H, I, J (ch17 L688). Alternate model scope
(D2 / G-external / `G_eff`-as-input) leaves F and the matrix-derived criterion
open (ch17 L678-686, appH L4557-4559).

## Author decision needed

**One item, STRUCTURAL - author only, not proposed as default.** The
covariant-completion option already recorded in the manuscript (appH
L3788-3792: "A covariant completion of the action may therefore be a
necessary structural ingredient for a diffeomorphism-invariant quadratic
action, but it is not sufficient for Problem~B, which also requires
entanglement stationarity, the area contribution, and their relation to the
emergent metric"). Lemma 1 of this package shows the completion grammar
`\mathcal C_B` as written cannot self-supply the tie; if the author ever wants
to add world-covariant tie structures at the action level (terms built from
condensate/frame data carrying both world and tangent indices), that is a
structural change to the NAMCG core: it adds slots to the grammar, invalidates
Lemma 1 and Prop 1 as stated for the enlarged class, and touches
`def:composite-metric`, `ass:nondeg`, ch17 items B/D1/F and the F ledger
entry. Constraint on any such exploration: spacetime stays emergent - added
structures must be built from matrix/condensate data, never from a fundamental
metric or non-emergent spacetime object. This package proposes no such change;
the option is listed only so the gatekeeper and orchestrator do not mistake
the no-go for a prohibition on it. No other author decision is needed; the
RESEARCHER-DECISION-type choices in this round (disposition, rigor level,
avenue ranking, verdict wording) were resolved in "Decisions Taken".

## Remaining open step

To close Problem F's ORIGINAL target (ch17 item 6: `A,B,C` and the
sign/scheme dependence of `G_eff` computed from specified operators;
`G_eff` not an input), still required, in addition to everything the ledger
missing step (appH L4565-4572) already lists:

1. **A derived tie ingredient, or a replacement** (the discharge clause,
   appH L5092-5095). This package narrows it to exactly two branches: route
   (i) - derive the Problem A coframe identification for the Poisson-limit
   `\Theta` tie (appH L5152-5155; the operator side is already built,
   appH L5120-5178) - or the "another derived ingredient" branch via a D1
   locked-frame derivation whose dictionary-independence is an OPEN ROUTING
   QUESTION (read the Problem D1 ledger entry and `ass:frame-lock`, then
   decide). In-grammar self-supply is ruled out (Lemma 1 + Theorem).
2. **Specified operators** for the gauge-fixed fluctuation, Goldstone,
   diffeomorphism-ghost and local-Lorentz-ghost sectors with weights
   (appH L4566-4567), consuming D1 output (ch17 L653-656: D1 must "specify
   the `\omega,A_\mu,B` and ghost operators needed by Problem~F"); today
   `\omega`'s operator is unspecified (appH L4592-4593).
3. Per-sector proper-time limits; massive threshold functions if masses are
   resummed; the continuation; the finite-counterterm scheme (appH L4567-4570).
4. Evaluation of the weighted `a_1` and curvature-linear `a_2` contributions
   in that scheme, then the sign/scheme dependence of `G_eff` (ch17 L723-725).

Items 2-4 are unchanged by this package; item 1 is constrained (two branches,
one gated on A, one unverified). The package closes none of them.

## Special instructions for the gatekeeper

**Scope limits - what must NOT be asserted from this package:**

1. That Problem F (or any problem) is closed, or any status/priority/
   classification change. F stays OPEN / CRITICAL PATH / PROGRAMME
   CONDITIONAL.
2. That the no-go extends beyond `\mathcal C_B` (Sec. 5.1). The non-extension
   list is part of the result: Presentation A actions, tie-object-containing
   actions, varied scaffolds, non-perturbative/measure/lattice effects, and
   unspecified D1 sectors are all outside the claim.
3. That the two-point function "cannot resemble" an operator on a conformally
   rescaled metric on special backgrounds. The definitional boundary of Sec.
   5.4 is load-bearing: the claim is about which geometric data enter the
   operator construction, not about numerical coincidences on conformally
   flat backgrounds.
4. That avenue 2 (D1 locked frame as tie) works, or that avenue 1 (route (i))
   is available now. Avenue 2 is an open routing question; avenue 1 is gated
   on Problem A (ch17 L674-676).

**What to re-derive or re-check (priority order):**

- **Lemma 1's induction**, especially the (C6) extension: whether any
  gauge-fixing/ghost completion built from grammar objects could seed a
  non-`g^{(0)}` world structure. The only concrete data point is item-230's
  displayed FP operator (site-local, `A_\mu`-blind); a diffeomorphism-ghost
  sector cannot even be written without diffeomorphism invariance, which is
  the displayed paragraph's own point (appH L5077-5084).
- **Prop 1's all-orders slot induction** (flagged as the honest weak point;
  tree level is machine-exact, Check B).
- **The compatibility claim** (rewritten per review-r1 F2; the prior
  containment/subset wording is withdrawn): that the displayed no-go's
  scaffold, regulator, gauge-fixing and vacuum hypotheses are
  specialisations of `\mathcal C_B` clauses (C3), (C6), (C4), but its
  linear composite-metric-fluctuation hypothesis is not (it presupposes
  the identification-level composite metric, outside the grammar per C7
  and verdict (iv)); that the displayed class is `\mathcal C_B` plus that
  identification plus linearity, not a literal subset; and that the
  Theorem's curvature statement subsumes appH L5089-5092 (both concern
  generated operators; the identification is assumption-level in both
  settings, Sec. 5.4) rather than contradicting it.
- **Check B's polynomial identity** by hand: `M_mu^dag M_nu = p_mu p_nu 1 +
  i p_mu B_nu - i p_nu B_mu^dag + B_mu^dag B_nu`, then the relabelling that
  combines the linear terms via the symmetry of `g^{(0)}`. (A drafting error
  once called the top-degree part "degree 4"; it is degree 2 in `p` because
  `Q` is a trace of two covariant momenta - the script and text now agree.)
- **Check D's convention**: the identity `R = -6 Omega^{-3} Box Omega` is
  verified symbolically for `g = Omega^2 delta` in 4D Euclidean signature;
  D3 verifies the manuscript's own displayed identity (appH L4968-4970),
  which is the convention-independent evidence that the sign/normalisation
  matches the manuscript's Euclidean-section usage.
- **Every verbatim quote** against the pinned files (appH sha1 `969868f3...`,
  ch17 `76e2d8bf...`, ch03 `97f4fd9c...`, ch08 `0bfbb4c6...`, ch04, ch10 -
  line numbers as recorded under "Source reading").
- **The script's positive controls**: run `python -I verify231_r1.py` and
  confirm `ALL CHECKS PASS (47 pass / 0 fail)`, 13 `FIRED` controls, and the
  sha1 of the script matches the round-2 de-duplicated value `f2b3ca0b...`
  recorded under "Verification scripts". The round-2 edit removed only the
  verbatim duplicate Check A block and the fresh output is byte-identical
  to the round-1 output, so the 47/0 and 13-FIRED invariants are
  unchanged. Note the prior partial run's controls had inverted polarity
  (recorded in the script header and "Verification scripts"); the
  de-duplicated revision is the one to test.
- **The triage claims** consumed from the JOURNAL source log (scout Task 4,
  chain-4 parked): these are pointers, not authority; if the gatekeeper
  re-reads `reports/sme-scout-20261215-1733.md` and finds a tie mechanism
  route this package missed, the avenue ranking in Sec. 5.6 must be revised.

**Process notes.** No `chapters/` file is touched by this package, so the
full-scan trigger (c) does not fire on the proposal side; the gatekeeper
follows its own protocol. No payload, so no kit guards, no PRE/INS/POST, no
compile certificate. This round responds to `review-r1.md`
(ACCEPT WITH REQUIRED REVISIONS, findings F1-F5): `proposal-r1.md` is
preserved byte-unchanged for the diff; the F1/F2/F5 corrections recorded
under "Round 2 revisions" supersede the flagged r1 text; no round of this
item left any manuscript-bound text (RECORD-ONLY throughout), and F4
requires no action here.
