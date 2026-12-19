# Proposal 234-a-coframe-matter-coupling-alignment, round 1

## Result

**BOUNDED NEGATIVE on route R1 (specified matter coupling + derived
alignment), with the exact hypothesis class, a non-extension list, and a
ranked fork menu.** Problem A's route-(i) coframe identification
(appH L5152-5155, "This identification is not derived") is attacked by the
dispatched avenue: supply a matrix-motivated matter coupling filling the
`eq:Smatrix`/`S_matter` placeholder (ch03 L166-170) and derive from the
coupled field equations whether \(\langle\Phi^A{}_\mu\rangle\) aligns with
the \(\Theta\)-built coframe \(e(\Theta/\ell^2)\), or whether the coupling
deforms the `eq:V` vacuum manifold so the \(e^Te=\mathbb I\) obstruction is
evaded in a derived way.

Findings (all established within the stated class; see Claim classification):

1. **Coupling inventory (Sec 4.1).** Every matrix-motivated coupling the
   manuscript itself contemplates - the Weyl-map/star-product sector
   (ch03 L166-170), the adjoint commutator transfer of `ass:dictionary`
   (forced by the displayed item-127 no-go at ch03 L362 to the
   \(K\)-built kinetic tensor), the Yukawa-type locking term (ch03 L259-260),
   and the cubic \(C_{\mu\nu\lambda}\)-term (pure \(\hat X\)) - either
   reduces at leading Poisson order to the forced system (kinetic + `eq:V`
   condensate potential), contains no \(\Phi\) at all, or vanishes
   identically. The fermionic determinant, the Moyal corrections and a
   dynamical operator-valued \(\Theta\) are displayed as outside the
   leading class.

2. **Scaling lemma (Sec 4.2, new derivation-grade content).** For the forced
   leading-order system, the alignment ansatz \(\Phi=v\,e(\Theta)\) is NOT a
   universal solution of the coupled field equations: the residual
   \(R(\Theta)\) is a Laurent polynomial under \(\Theta\to s\Theta\) with
   weights \(\{-1,-3,-5\}\) and under \(\ell\to s\ell\) with weights
   \(\{+2,+2,+6\}\); the top coefficients \((\lambda v^2/2)\rho\,E\,E E^T\)
   are products of invertible factors, hence nonzero. Alignment holds only on
   a proper subvariety of \(\Theta\)-jet space; for constant \(\Theta\) the
   subvariety is exactly the item-233 complex-structure class. Moreover no
   constant rescaling of the scale tie \(\ell\) makes the residual an
   identity, and for generic background \(\Theta\) (with
   \(\lambda_1(x)\neq\lambda_2(x)\) on an open set, \(\pm i\lambda_j\) the
   eigenvalues of \(\Theta\)) the pointwise defect condition
   \((\Theta/\ell^2)^2=-\mathbb I\) is unachievable for any
   \(\ell(x)\neq0\), so no field-dependent scale tie repairs the subclass
   obstruction either (Sec 4.2 item 2) - a strengthening of route R2.

3. **Selection/energy obstruction (Sec 4.3).** The aligned configuration is
   strictly above the vacuum-manifold minimum for every \(\Theta\) outside
   the CONSTANT item-233 subclass: the Euclidean energy difference against
   the constant vacuum representative is
   \(v^2\rho\,K_E^{22}\,\mathrm{tr}(\partial E\,\partial E^T)
   +(\lambda v^4/4)\mathrm{Tr}((EE^T-\mathbb I)^2)>0\), with equality iff
   \(\partial\Theta=0\) and \((\Theta/\ell^2)^2=-\mathbb I\) pointwise. Even
   a non-constant \(\Theta\) inside the pointwise subclass (a conjugated
   complex structure) has strictly positive gradient energy. Since
   \(\Theta\) is background data in the leading analysis (ch03 L112-114),
   nothing in the displayed dynamics selects the aligned member.

4. **Deformed-vacuum branch: no matrix-motivated mechanism (Sec 4.4).**
   The displayed index grammar has no invariant contracting \(\Theta\)'s
   coordinate indices with \(\Phi\)'s internal indices; the only bridge is
   the assumed frame-lock (`ass:frame-lock`; `eq:vev-is-frame` "after the
   internal and tangent bases have been identified") - item-233 missing
   input (d)/route R3. Granting a hand-written bridge, the deformed
   potential's value on the ansatz is \(2U(m_1)+2U(m_2)\) with
   \(m_j=v^2\ell^4/\lambda_j^2\) the (doubly degenerate) eigenvalues of
   \(v^2EE^T\), and algebraic criticality forces \(f(m_1)+f(m_2)=0\),
   \(f(m)=mU'(m)\): for arbitrary background \(\Theta\) this pins \(U\)
   constant; for fixed \(\Theta\) it selects \(\Theta\) onto a special
   eigenvalue curve (dynamical-\(\Theta\), out of class). Jet-degree
   separation excludes derivative couplings from the algebraic classes. The
   natural double-commutator dressing shares the principal symbol \(-K\)
   with the forced kinetic tensor and is proportional to it on the
   displayed-type family (Sec 4.5, check E2b-E2c) - recorded as an honest
   refinement that does not reopen the positive branch, because the algebraic
   defect remains uncancellable.

Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label
changed or proposed. Disposition: RECORD-ONLY (item-231/233 precedent); no
manuscript payload proposed in this round.

## Target and status

- **Problem:** A (matrix-to-modular map), `sec:status-A`. Ledger label read
  live at appH L14-19 this pass: "Status: OPEN. Priority: CRITICAL PATH for
  the matrix-derived label. Completion: PROGRAMME CONDITIONAL." The Missing
  step (appH L2190-2197) is the error-controlled identification of the
  algebraic inclusion generated by \(K_0\) (or \([\hat X,\Phi]\)) with
  \(H_D\) or \(U_{\mathrm{ent}}\) before the composite metric is defined;
  it stays BLOCKED and unrouted, untouched by this edge.
- **Frontier edge:** `A.coframe-matter-coupling-alignment` (gap A, chain-4
  head, rank 1, untried), read in full from `reports/graph/frontier.yaml`
  this pass. Its `requires_symbols`: missing input (a)/(b) of item-233
  proposal-r2 Sec 4.6 (a SPECIFIED matter coupling filling the `eq:Smatrix`
  placeholder with a vacuum-selection mechanism beyond the assumed
  `eq:VEV`/`ass:frame-lock`), and "the alignment derived from the coupled
  field equations: \(\langle\Phi^A{}_\mu\rangle\) proportional to
  \(e(\Theta/\ell^2)\) - i.e. the appH L5152-5155 identification DERIVED
  from matrix/condensate data, not posited - or an exact obstruction to it".
  The `closable_now` field names both branches: positive (alignment lemma,
  PROGRAMME-CONDITIONAL) and negative ("an exact obstruction to the
  alignment inside the stated class - recorded with its exact class, a fork
  whose relaxation menu is the review's ranked list (R2, R3), not a stop").
- **Original target of the edge:** derive the route-(i) identification
  \(\langle\Phi\rangle/v = e(\Theta/\ell^2)\) from matrix/condensate data,
  or exactly obstruct it; the consumer is the Problem-F `ass:emergent-op`
  discharge clause (appH L5092-5095, route (i)) and the item-231 C7
  boundary; the DERIVED-status gate is ch17 L671-676 ("A derivation of B or
  F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only after
  Problem~A is") - any positive stays PROGRAMME-CONDITIONAL.
- **Status after this package:** the edge's negative branch is delivered:
  an exact obstruction to the alignment inside the stated matrix-motivated
  class (the scaling lemma), plus the selection/energy obstruction and the
  grammar obstruction on the deformed-vacuum branch. The identification
  remains NOT DERIVED (appH L5155 stands, strengthened not contradicted);
  route (i) remains open only on the item-233 subclass and via the ranked
  fork menu (Sec 4.7). Problem A: OPEN / CRITICAL PATH / PROGRAMME
  CONDITIONAL - unchanged, none proposed.
- **Discrepancy flag:** none found between the frontier edge record, the
  ledger ## 233 entry, and the manuscript passages. The ledger ## 233
  routing text (L7663-7666) names R1 exactly as dispatched.

## Source reading

**Digest + targeted reads.** The dispatch states the digest is compact with
tree-hash bb00f6f9d7c87c84 and DIGEST CURRENT; `scratch/digest.md` was used
for navigation only and not re-verified this pass (the tree is permanently
dirty; per the standing memory note, DIGEST CURRENT is not evidence of
freshness - the load-bearing pins were re-read live instead). Pins confirmed
at dispatch: `chapters/appH-microscopic-proofs.tex` byte-unchanged
(sha1 prefix 969868f3..., 1,353,883 B, 6778 lines). No unreadable files.

Read IN FULL (the passages this proposal cites, edits or relies on):

- `chapters/ch03-matrix-action.tex` L96-205 (def:matrix-coords, eq:NC,
  eq:LUV-def, eq:Smatrix with the \(S_{\mathrm{matter}}(\Psi,\hat X^\mu)\)
  placeholder, the L166-170 Weyl-map paragraph "The existence of such a map
  is enough for now", def:matrix-coords-ext with the \(\eta_{IJ}\)
  contraction grammar); L203-297 (eq:Smicro, eq:Dmu-Phi, eq:V,
  eq:vacuum-manifold, eq:VEV, ass:frame-lock, the L259-260 "Yukawa-like
  couplings" sentence for \(N>4\), eq:Phi-transform); L300-369
  (eq:split-preview, eq:Phi-eom, eq:gauge-eom, ass:dictionary with the
  item-127 kinetic-sign no-go at L362).
- `chapters/appH-microscopic-proofs.tex` L5098-5172 (the Poisson-limit
  paragraph: the displayed scalar-sector operator \(\mathcal O_s\), the
  Euclidean-section convention note L5117-5118, the Frame paragraph
  L5143-5155 with the identification target, the connection sector);
  L5240-5294 (the "what four matrix coordinates can supply" paragraph, the
  displayed iff at L5272, the closing scope at L5274, the
  "more than four coordinates" paragraph, the conjugate-coordinate class,
  and the start of the connection-sector torsion paragraph with the Jacobi
  hypothesis); L2190-2197 (Problem A Missing step); L11-20 (Problem A
  ledger label, re-read live this pass).
- `chapters/ch04-vierbein-emergence.tex` L75-159 (Repair II,
  eq:higgs-frame, eq:vev-is-frame with "after the internal and tangent
  bases have been identified", def:vierbein, "the two repairs do not
  agree").
- `chapters/ch17-agenda.tex` L660-689 (the A-gate L671-676 verbatim; the
  alternate-scope paragraph).
- `reports/graph/frontier.yaml`: the edge
  `A.coframe-matter-coupling-alignment` in full (named_as, requires_symbols,
  available_from, missing_inputs, prior_attempts, rank_reason,
  lead_for_researcher, closable_now) via targeted grep; the file (3.2 MB)
  was never read whole.
- `reports/ledger.md` ## 233 (L7602-7681) in full.
- `proposals/233-a-coframe-identification-route-i/proposal-r2.md` Sec 4.4
  (derivability inventory), 4.5 (bounded negative + exact hypothesis
  class), 4.6 (missing inputs (a)-(d), C7 sharpening), 4.7 (ranked routes
  R1-R4), 4.8 (comparison with the original target).

Not read (not needed; recorded for honesty): the full ch03 beyond L369,
the full appH, the SME scout reports (the dispatch marks the latest as
triage-only with the standing Task-4 A/B conflation caveat), other proposal
folders. No full scan is mandatory for this package (no definition,
assumption, scope statement or status passage is changed; RECORD-ONLY).

## Research and reasoning

### 4.0 Setting and notation (all displayed; quotable record)

Work in the four-coordinate Poisson-limit setting of appH L5265-5266 and
L5100-5108: real nondegenerate \(\Theta^{\mu\nu}(x)\), matrix/frame indices
contracted with \(\eta=\mathrm{diag}(-1,1,1,1)\), \(\rho=1/|\operatorname{Pf}\Theta|\),
\(K^{\mu\nu}=\eta_{\alpha\beta}\Theta^{\alpha\mu}\Theta^{\beta\nu}\),
\(\omega=\Theta^{-1}\), the coframe \(e^A{}_\mu=\eta^{AB}\omega_{\mu B}\)
(appH L5143-5144) and its \(\ell\)-scaled form
\(e=\eta^{-1}\hat\omega\), \(\hat\omega=(\Theta/\ell^2)^{-1}\)
(appH L5272). In plain-matrix language (contravariant \(\Theta\)
components, pinned by check F of the verification script):
\(E=\ell^2\,\Theta^{-1}\eta^{-1}\) has entries \(E_{\mu A}=e^A{}_\mu\),
\(\Omega=\hat\omega=\ell^2\Theta^{-1}\), and the exact algebraic identity
\(EE^T+\Omega^2=0\) holds (delta contraction of the frame index), so
\(\Phi^\dagger\Phi=v^2\mathbb I\) at \(\Phi=vE\) iff \(\hat\omega^2=-\mathbb
I\) iff \((\Theta/\ell^2)^2=-\mathbb I\) - the displayed iff of appH L5272,
independently re-verified (check A; item-233 check B is quotable record,
this is an independent re-verification, not a re-derivation of the
construction). The alignment target is the ansatz

\begin{equation}
  \Phi(x)=v\,E(x),\qquad E=\ell^2\,\Theta(x)^{-1}\eta^{-1},
  \tag{A}
\end{equation}

the identification reading of appH L5272 ("with the internal index
contracted with \(\delta\) and the locked block real"), with \(\ell,v,\lambda
\neq0\). The forced leading-order field equations are the two displayed
readings: the \(K\)-transfer reading (the matrix commutator transfer of
`ass:dictionary`, whose quadratic class is forced by the item-127 no-go at
ch03 L362 to the \(K\)-built kinetic tensor, with the displayed scalar-sector
operator \(\mathcal O_s=-\rho^{-1}\partial_\mu(\rho K^{\mu\nu}\partial_\nu\cdot)\),
appH L5120-5123) and the `eq:Smicro` reading
(\(\sqrt{-g^{(0)}}\,g^{(0)\mu\nu}\)-kinetic, eq:Phi-eom ch03 L309-316;
item-233 inventory item 1: displayed as a \(\Theta\)-free equation in
\(g^{(0)}\)-variables). The two readings carry different \(\Theta\)-scaling
weights for the kinetic term (\(\rho K^{\mu\nu}\) is scale-invariant;
\(\sqrt{|g^{(0)}|}\,g^{(0)\mu\nu}=\ell^4\rho^2K^{\mu\nu}\) scales as
\(s^{-2}\) under \(\Theta\mapsto s\Theta\) - addendum script), but the
lemma's conclusion is reading-invariant because the cubic defect
coefficient is nonzero in every reading (4.2, reading-invariance
paragraph). Signs do not matter for the lemma; the Euclidean-section
convention of appH L5117-5118 is used for the energy argument.

### 4.1 The coupling inventory: what "matrix-motivated" can mean here

The dispatch constraint: any matter coupling must be motivated by the
matrix-model structure (built from \(X^\mu\), \(\Phi\), the `eq:NC`/
`eq:Smatrix` data), not ad-hoc. Enumerating the couplings the manuscript
itself contemplates, with verbatim anchors:

- **(M1) Weyl-map / star-product matter sector.** ch03 L166-170: matter
  fields "are functions of the matrices \(\hat X^\mu\) in the sense of the
  Weyl map associated with \(\Theta^{\mu\nu}\)"; "The existence of such a
  map is enough for now." At leading Poisson order the star product reduces
  to the ordinary product; the Moyal corrections are displayed as "not small
  at momenta of order \(\LUV\)" but dropped in the leading analysis (appH
  L5113-5115). **Outcome:** no \(\Theta\)-data beyond the kinetic transfer
  enters the \(\Phi\) equation at leading order; the corrections are
  out-of-class (non-extension list (a)).
- **(M2) Adjoint commutator transfer.** `ass:dictionary` (ch03 L345-364):
  \([\hat X_\mu,\hat\Phi]\longleftrightarrow i\Theta_{\mu\nu}D^\nu\Phi\);
  the quadratic commutator term "is required to generate the kinetic term
  in~\eqref{eq:Smicro} ... a matching condition, not an established
  result", sharpened by the displayed item-127 no-go: within the quadratic
  transfer class every \(\eta\)- or \(g^{(0)}\)-contracted transfer yields
  the \(K\)-built kinetic tensor. **Outcome:** the leading-order \(\Phi\)
  sector is forced to kinetic (K-built or \(g^{(0)}\)) + an algebraic
  potential; this is the system analyzed in 4.2-4.3.
- **(M3) Yukawa-type locking.** ch03 L259-260: for \(N>4\) the extra
  internal directions "must either decouple or be locked by additional
  Yukawa-like couplings." Index grammar: such a term is an invariant
  polynomial in \(\Phi^\dagger\Phi\)-type internal contractions; it locks
  extra directions to the VEV and carries no coordinate-index data.
  **Outcome:** its minimum condition lives on the same internal-invariant
  family as `eq:V`; no \(\Theta\)-coordinate bridge is created (4.4).
- **(M4) Cubic condensate term.** \(C_{\mu\nu\lambda}\operatorname{Tr}
  ([\hat X^\mu,\hat X^\nu]\hat X^\lambda)\) (eq:Smatrix): pure \(\hat X\);
  with \(c\)-number \(\Theta\) the commutator is exactly \(i\Theta^{\mu\nu}
  \mathbb I\), so the term is a linear source in \(\hat X\) - still no
  \(\Phi\) (item-233 inventory item 3, quotable). **Outcome:** irrelevant
  to alignment unless a matter version is supplied; none is named in the
  manuscript (non-extension list (d)).
- **Natural dressings that vanish or are differential (Sec 4.5, checks
  E1-E2).** \(\operatorname{Tr}(\Phi^\dagger[\hat X_\mu,\hat
  X^\mu]\Phi)=i\Theta_\mu{}^\mu\operatorname{Tr}(\Phi^\dagger\Phi)=0\)
  exactly (antisymmetric \(\times\) symmetric): the most obvious way to
  dress \(\Phi\) with \(X\)-bilinears dies identically. The
  double-commutator dressing \([\hat X_\mu,[\hat X^\mu,\hat\Phi]]\) has
  Poisson limit \(-\{x_\mu,\{x^\mu,\cdot\}\}\), a second-order differential
  operator with principal symbol \(-K\) - it cannot deform the algebraic
  vacuum manifold, and its residual is proportional to the kinetic residual
  on the displayed-type family (a genuine refinement, recorded honestly;
  it does not cancel the algebraic defect, 4.4/4.5).
- **Out-of-class by the displayed record:** fermionic determinants /
  one-loop effective potentials (appH L5253-5254: the computation "does not
  ... treat ... fermionic or additional scalar fields"), Moyal corrections
  at the cutoff (L5113-5115), dynamical operator-valued \(\Theta\) (ch03
  L112-114: the leading analysis uses \(c\)-number \(\Theta\)), a
  \(\Phi\)-\(a^\mu\) connection-sector vertex (the displayed connection
  sector L5157-5171 is quadratic in \(a^\mu\); no \(\Phi\)-\(a\) vertex is
  named).

Conclusion of the inventory (established, bounded by the displayed class):
every matrix-motivated leading-order candidate either (i) reduces to the
forced system kinetic + `eq:V`-type potential, (ii) contains no \(\Phi\), or
(iii) vanishes or is a higher-derivative operator. The alignment question
therefore reduces exactly to: does the forced system derive (A), and can an
invariant-potential deformation make (A) a critical point? Sections 4.2-4.4
answer: no, no, and no-within-the-class.

### 4.2 The scaling lemma (established identity; check B1)

**Lemma (alignment is not a universal solution).** Fix the forced leading
system in the \(\rho\)-multiplied (numerator) form the script verifies:
kinetic operator \(T[e]=\partial_\mu(\rho K^{\mu\nu}\partial_\nu e)\) - the
numerator of the displayed \(\mathcal O_s=-\rho^{-1}\partial(\rho K\partial
\cdot)\) - and potential term
\(P[\Theta]=\tfrac{\lambda v^2}{2}\,\rho\,e\,(e^Te-\mathbb I)\) arising from
the `eq:V`-type defect at \(\Phi=v\,e\) (delta contraction). Define the
alignment residual

\begin{equation}
  R(\Theta)\;=\;T[e]\;+\;P[e],
  \tag{R}
\end{equation}

evaluated on the coframe ansatz (A). Then:

1. Under the \(\Theta\)-scaling \(\Theta\mapsto s\Theta\) (\(s\) constant,
   \(\ell\) fixed): \(e\mapsto s^{-1}e\), \(K\mapsto s^2K\),
   \(\rho\mapsto s^{-2}\rho\), \(\partial\) neutral. Hence
   \(R(s\Theta)=s^{-1}T_0+s^{-5}C_5+s^{-3}C_3\) with weights
   \(\{-1,-3,-5\}\), where \(C_5\) collects the cubic
   \(\rho\,e\,e\,e^T\) term of the defect and \(C_3\) the linear
   \(\rho\,e\) term; \(T_0\) is the kinetic weight \(-1\) piece. The
   coefficients are Laurent-polynomial matrices in the jet variables of
   \(\Theta\) and its derivatives, and the top-weight coefficient \(C_5\) is
   nonzero as a polynomial (its entries contain factors \(\ell^2\Theta^{-1}\)
   with \(\det(\rho\,e\,e\,e^T)\neq0\) - verified symbolically on the full
   6-dimensional antisymmetric symbol space). Therefore \(R\not\equiv0\) as
   a function of the jet data: **there is no identity \(R(\Theta)=0\)**.
   The conclusion is reading-invariant: multiplying the kinetic term by the
   nonvanishing factor \(\rho^{-1}\) (the \(\mathcal O_s\) form; kinetic
   weight \(+1\)) or passing to the `eq:Smicro` \(g^{(0)}\)-density (with
   \(G=\ell^4K^{-1}\) and \(\sqrt{|g^{(0)}|}\,g^{(0)\mu\nu}=\ell^4\rho^2
   K^{\mu\nu}\), kinetic weight \(-3\); the \(\ell^4\rho\) density factor
   is \(\Theta\)-dependent - check F pins the identities) shifts only the
   kinetic weight, while the cubic defect coefficient (weight \(-5\))
   stays nonzero in every reading; distinct powers of \(s\) must vanish
   separately in all cases.
2. Under the \(\ell\)-scaling \(\ell\mapsto s\ell\) (\(\Theta\) fixed,
   \(s\) constant): \(e\mapsto s^{2}e\), weights \(\{+2,+2,+6\}\)
   (kinetic, defect-linear, defect-cubic), top coefficient
   \(\tfrac{\lambda v^2}{2}\rho\,e_0\,e_0\,e_0^T\neq0\) (same
   invertibility; check B2, symbolic). Hence no constant rescaling of
   \(\ell\) can balance the defect against the kinetic term: \(R\) is not
   an identity in the jet data for any constant \(\ell\). For
   field-dependent \(\ell(x)\): the defect vanishes pointwise only where
   \(e^Te=\mathbb I\), i.e. (check A identity, \(e\) invertible) where
   \((\Theta/\ell^2)^2=-\mathbb I\) - equivalently, with \(\pm i\lambda_j\)
   the pointwise eigenvalues of \(\Theta\), where
   \(\lambda_1(x)^2=\lambda_2(x)^2=\ell(x)^4\). For a generic background
   \(\Theta\) (\(\lambda_1\neq\lambda_2\) on an open set) no choice of
   \(\ell(x)\neq0\), pointwise or smooth, makes the defect vanish;
   off-subclass alignment would then require an exact kinetic-defect PDE
   balance, for which the weight mismatch rules out any rescaling-type
   universal mechanism. This
   **strengthens the item-233 route-R2 caveat**: the \(\ell\)-tie is
   necessary (the displayed iff is scale-invariant in the right
   combination) but provably insufficient alone.
3. On the constant item-233 subclass \(\hat\omega^2=-\mathbb I\) the defect
   vanishes identically (control; check C CONTROL), recovering the displayed
   iff; the content of the lemma is that the vanishing locus is a proper
   subvariety of the 6-dimensional bivector space with its first jet, not
   everything.

**Consequence.** The alignment ansatz (A) is a solution of the forced
coupled system only on a proper subvariety of \((\Theta,\partial\Theta)\)-jet
space. A derivation of (A) as a theorem about *generic* matrix data would
require the residual to vanish identically, which it does not. The
subvariety is exactly where the two branches of 4.3 live: either the
selection dynamics picks it out (impossible for background \(\Theta\),
4.3) or a potential deformation reshapes the vacuum manifold (impossible
within invariant polynomial potentials, 4.4).

**Verification (check B1, `verify234_r1.py`).** Symbolic jet construction on
the full 6-symbol antisymmetric \(\Theta\) space with first derivatives
(90 symbols total; jet matrices \(t,d1,d2\)): builds \(e,\rho,K,R\) as exact
rational functions, substitutes \(\Theta\mapsto s\Theta\) and
\(\ell\mapsto s\ell\), cancels to confirm the weight supports
\(\{-1,-3,-5\}\) and \(\{+2,+2,+6\}\) with nonzero top coefficients
(\(\det\neq0\) checks on \(C_5\) and the \(\ell\)-top matrix). Positive
control: the subclass control of check C returns \(R=0\) exactly. The jet
construction is the slow part of the script (exact rational simplification
of 90-symbol Laurent matrices); the reproduction pack (Verification scripts
section) records the run status and time.

### 4.3 The selection/energy obstruction (established within the class; check D)

The scaling lemma rules out identity; the remaining positive route for (A)
would be a *selection* principle: the coupled dynamics picks the aligned
member of the vacuum manifold out of the defect locus. In the Euclidean
section of the forced system (appH L5117-5118 convention; \(\rho>0\) by
absolute Pf, \(K_E\) positive definite on the Euclidean section, check D):

\begin{equation}
  \Delta\;=\;v^2\rho\,K_E^{22}\,\operatorname{tr}(\partial_2E\,\partial_2E^T)
  \;+\;\frac{\lambda v^4}{4}\operatorname{Tr}\big((EE^T-\mathbb
  I)^2\big)\;\ge\;0,
  \tag{D}
\end{equation}

the energy-density difference between the aligned configuration \(\Phi=vE\)
and the defect-free `eq:V` vacuum, per unit coordinate volume in the
displayed single-variable reduction (only \(\mu=\nu=2\) terms survive for
the single-variable families; the general statement is the full gradient
energy \(v^2\operatorname{tr}(\partial_\mu E\,K^{\mu\nu}\partial_\nu E^T)\)
plus potential, both nonnegative). Equality holds **iff**
\(\partial_\mu\Theta=0\) *and* \((\Theta/\ell^2)^2=-\mathbb I\) pointwise -
the constant item-233 subclass, up to the pointwise reading of the algebraic
condition.

Three consequences, all recorded:

1. **Non-constant pointwise-aligned configurations pay gradient energy.**
   The conjugated complex-structure family
   \(\Theta(x)=\ell^2\,\mathrm{Rot}(\theta(x))\hat J\,\mathrm{Rot}(\theta(x))^T\)
   with non-constant \(\theta\) stays pointwise in the item-233 subclass
   (conjugation preserves \(J^2=-\mathbb I\) and
   \(\operatorname{Pf}\Theta=\ell^4\operatorname{Pf}\hat J\) is constant -
   check D verifies both, evaluating at \(\ell=2\) where
   \(\operatorname{Pf}=16\)) but has \(\partial E\neq0\), so
   \(\Delta>0\) strictly:
   the aligned configurations that are *not* the constant subclass are
   genuine excited states of the forced system. Nothing about the leading
   dynamics makes them the minimum.
2. **\(\Theta\) is background data; nothing selects.** ch03 L112-114 fixes
   \(\Theta^{\mu\nu}\) as a given \(c\)-number matrix in the leading
   analysis (the dynamical operator-\(\Theta\) route is out-of-class per the
   displayed record). Since the aligned member is a property of \(\Theta\),
   not of the condensate, no dynamics in the forced system can prefer it:
   for every non-aligned generic \(\Theta\) the defect
   \(\Delta>0\) is a cost, and the condensate's ground state remains the
   `eq:V` vacuum manifold - on which the frame identification (A) is the
   *assumed* `ass:frame-lock`/`eq:vev-is-frame` bridge, not a derived
   output (ch04 L75-159; item-233 missing input (d)).
3. **The alignment locus has positive codimension.** By the scaling lemma
   and check C (the residual is nonzero on constant generic \(\Theta\) and
   on the Jacobi-satisfying non-constant family
   \(\Theta^{01}=a,\ \Theta^{23}=b_0+b_1x^2\) - the script's single variable is the coordinate \(x^2\) itself (single-variable reduction); the family is nondegenerate
   \(\operatorname{Pf}\neq0\), unimodular \(\partial_\mu(\rho\Theta^{\mu\nu})
   =0\), Jacobi-verified - the displayed-type admissible family of
   appH L5292), the aligned locus is a proper subvariety: the "selection"
   would have to act exactly on it, and the forced system's minimum does
   not.

**What is not claimed.** This is a no-selection result *within the forced
leading system* (kinetic transfer forced by the item-127 no-go + `eq:V`-type
algebraic potential, \(c\)-number background \(\Theta\), no fermionic
determinant, no Moyal corrections). It does not exclude a selection
mechanism from out-of-class data - those are the non-extension list of
4.6/7 and the open avenues of 4.7.

### 4.4 The deformed-vacuum branch: grammar lemma and spectrum obstruction

The dispatch's second positive branch: the coupling could deform the
`eq:V` vacuum manifold so that the \(e^Te=\mathbb I\) obstruction is evaded
in a derived way - the aligned coframe becomes a critical point of a
deformed potential without the algebraic condition \(\hat\omega^2=-\mathbb
I\) holding. Two independent obstructions, one grammatical and one
algebraic.

**Grammar lemma (established; structural).** The displayed index grammar of
the leading system has no invariant that contracts \(\Theta\)'s coordinate
indices with \(\Phi\)'s internal indices. Concretely: \(\Theta^{\mu\nu}\)
carries two coordinate (frame) indices from the \(\eta\)-contraction grammar
(`def:matrix-coords-ext`, ch03 L203-220); \(\Phi^I{}_A\) carries one
spacetime index and one internal index; the internal indices are contracted
only among themselves via \(\delta\) (trace forms) or via the internal
metric \(\eta_{IJ}\) of `def:matrix-coords-ext`. The only bridge between an
internal index and a coordinate index anywhere in the displayed record is
the *assumed* frame-lock: "after the internal and tangent bases have been
identified" (`eq:vev-is-frame`, ch04 L75-159; `ass:frame-lock`, ch03
L259-260 region) - which is exactly item-233 missing input (d) and route R3
(the D1 chain). A matter coupling built from the displayed grammar -
invariant polynomials in \(\Phi^\dagger\Phi\), \(X\)-bilinears, traces,
star products - cannot manufacture such a bridge: every candidate term
either (i) contains no coordinate-index data (M3, the cubic M4), (ii)
couples coordinate indices only among themselves (M2: \(\Theta_{\mu\nu}\)
between two coordinate slots), or (iii) dies by antisymmetry (4.1, E1).
This is a *class* statement: within the displayed grammar, no coupling
creates the identification data the alignment target needs. The identification
must therefore be *derived* - i.e. the frame-lock itself must be a theorem
about the condensate - which is route R3/D1, not a matter-coupling question.

**Spectrum obstruction (established derivation; E2d supplementary).**
Suppose a potential in the displayed internal-invariant family - a
polynomial \(U\) in the invariants of \(M=\Phi^\dagger\Phi\) (the `eq:V`
family; M3's Yukawa-type invariants for \(N>4\) live in the same
family) - deforms the vacuum manifold so that the aligned configuration
\(\Phi=v\,E\) is a vacuum *without* \(EE^T=\mathbb I\), for the given
background \(\Theta\). On the ansatz,
\(M=v^2EE^T\) and, by the exact identity \(EE^T+\Omega^2=0\) (check A) with
\(\Omega=\ell^2\Theta^{-1}\): a real antisymmetric \(4\times4\) \(\Theta\)
has the normal form with eigenvalues \(\pm i\lambda_1,\pm i\lambda_2\)
(\(\lambda_j>0\), \(\operatorname{Pf}\Theta=\lambda_1\lambda_2\)); since
\(J^2=-\mathbb I\) gives \((\lambda J)^{-2}=-\lambda^{-2}\mathbb I\),
\(EE^T=-\ell^4\Theta^{-2}\) has eigenvalues \(\ell^4/\lambda_j^2\), each
doubly degenerate. Hence

\begin{equation}
  V(vE)=\operatorname{Tr}U(v^2EE^T)
  \;=\;2U(m_1)+2U(m_2),\qquad m_j=\frac{v^2\ell^4}{\lambda_j^2}.
  \tag{N}
\end{equation}

For the standard `eq:V` the minimum is at \(m_1=m_2=v^2\), i.e.
\(\lambda_j^2=\ell^4\), i.e. \((\Theta/\ell^2)^2=-\mathbb I\) - the
displayed iff, re-derived. For a deformed \(U\), algebraic criticality of
the aligned configuration requires the gradient of \(V\) to vanish at
\(\Phi=vE\): varying \(\operatorname{Tr}U(\Phi^\dagger\Phi)\) with
\(\delta(\Phi^\dagger\Phi)=v(\delta\Phi\,E^T+E\,\delta\Phi^T)\) and
\(U'(M)\) symmetric gives the stationarity equation
\(E^TU'(v^2EE^T)=0\); multiplying on the right by \(E\) and tracing
(with \(M=v^2EE^T\): \(\operatorname{Tr}(U'(M)EE^T)=v^{-2}\operatorname{Tr}(U'(M)M)\))
gives the necessary scalar condition

\begin{equation}
  f(m_1)+f(m_2)=0,\qquad f(m)=m\,U'(m).
  \tag{N'}
\end{equation}

Two consequences. (i) *Arbitrary background \(\Theta\):* within the class,
\(\Theta\) is given data (ch03 L112-114) and \((\lambda_1,\lambda_2)\) -
hence \((m_1,m_2)\) - ranges over all of \((0,\infty)^2\). (N') for all
\((m_1,m_2)\) forces \(f\equiv0\) on \((0,\infty)\) (set \(m_1=m_2\)), so
\(U'\equiv0\) and \(U\) is constant: **no nonconstant invariant-polynomial
deformation can make the aligned configuration a vacuum for arbitrary
background \(\Theta\)**. (ii) *Fixed \(\Theta\):* (N') pins \((m_1,m_2)\)
to the curve \(f(m_1)+f(m_2)=0\) - a proper subvariety of the eigenvalue
plane. A deformation that "evades" the \(e^Te=\mathbb I\) obstruction thus
selects \(\Theta\) onto a special eigenvalue locus; selecting \(\Theta\) is
the dynamical-operator-\(\Theta\) route, which is out of class (ch03
L112-114; appH L5253-5254 family). Within the class the identification (A)
must hold for the given \(\Theta\), and nothing does the selecting.

*Verification connection.* The script's E2d check verifies the related
generic facts on random rational antisymmetric \(\Theta\) seeds (41, 42,
43): \([E,EE^T]\neq0\) and \(EE^T\) not proportional to \(E^TE\) (the
singular structure of the coframe matrix is nondegenerate, so no hidden
proportionality between the two Gram matrices exists), with the subclass
control \(EE^T=\mathbb I\). An earlier proportionality sketch - cancelling
the defect via \(EE^T=-\kappa E^TE\), forcing \(\kappa=-1\) and normality
\([E,EE^T]=0\) - is recorded in the JOURNAL as superseded by the cleaner
spectrum argument (N)/(N'); the E2d data supports the same conclusion
(generic \(E\) is not normal). Potentials built from internal invariants
*other* than \(M\) (e.g. \(E^TE\)-type contractions) follow the same
trace argument with the corresponding eigenvalue map - stated here as a
class extension, not separately scripted (conditional).

**Jet-degree separation (established; structural).** The algebraic defect
\((EE^T-\mathbb I)\) is jet-free (zeroth order in \(\partial\Theta\)). A
derivative coupling (M1 Moyal corrections, M2 higher transfers, E2
double-commutator dressing) contributes coefficients that multiply jet
orders \(|\alpha|\ge1\). Matching a jet-free defect to zero requires each
jet-order coefficient to vanish separately: the derivative couplings'
coefficients are forced to zero on the defect locus, and the algebraic
defect must be cancelled by algebraic data alone - which 4.4's two
obstructions rule out within the class. This is the precise sense in which
the E2 proportionality refinement (4.5) cannot rescue the positive branch.

### 4.5 The double-commutator dressing: an honest refinement (checks E1-E2)

Two "natural" \(X\)-bilinear dressings of the \(\Phi\) equation were
computed rather than assumed away, because a positive result there would
have reopened the deformed-vacuum branch:

- **E1 (vanishing).** \([\hat X_\mu,\hat X^\mu]=i\Theta_\mu{}^\mu\,\mathbb
  I=0\) exactly (\(\Theta_\mu{}^\mu=\eta^{\mu\alpha}\Theta_{\mu\alpha}=0\):
  antisymmetric \(\times\) symmetric; verified on random and symbolic
  inputs). Hence \(\operatorname{Tr}(\Phi^\dagger[\hat X_\mu,\hat
  X^\mu]\Phi)\equiv0\): the Casimir-type dressing carries no data.
- **E2 (differential, family-proportional).** The double-commutator
  dressing \([\hat X_\mu,[\hat X^\mu,\hat\Phi]]\) has Poisson limit
  \(-\{x_\mu,\{x^\mu,\cdot\}\}\), a second-order differential operator
  \(L_\Theta\) with principal symbol \(-K\) (verified: the \(x^2\)-coefficient
  \(c_2=-K^{22}\) symbolically and on families; check E2a). On the C2 family
  (\(\Theta^{01}=a\), \(\Theta^{23}=b_0+b_1x^2\)) one has
  \(\rho^2K^{22}=1/a^2\) constant along \(x^2\), and the ansatz residual
  satisfies

\begin{equation}
  T[e]+\rho\,L_\Theta[e]\;=\;0\quad\text{exactly on C2}
  \tag{P}
\end{equation}

  (check E2b: the \(\partial_2E\)-coefficient bracket is
  \(\tfrac{1}{2\rho}\partial_2(\rho^2K^{22})=0\) and the
  \(\partial_2^2E\)-coefficients cancel via \(c_2=-K^{22}\)). **Interpretation:**
  at leading Poisson order the natural adjoint dressing does not add
  independent dynamics on this family - it renormalizes the \(K\)-kinetic
  transfer by a constant factor. This is a genuine new finding about the
  dictionary's matching condition (it says the double-commutator term is
  *redundant* with the forced kinetic transfer wherever (P) holds), and it
  is recorded as such for the D1/`ass:dictionary` program.
- **E2c (no identity).** On a generic non-constant family (polynomial
  perturbations of C2), \(T+\rho L_\Theta\neq0\): (P) is a family
  coincidence (the constancy of \(\rho^2K^{22}\)), not an identity
  (verified symbolically and numerically, seeds as in the script).
- **Why this does not reopen the positive branch.** Even where (P) holds,
  \(L_\Theta\) is a differential operator: it contributes at jet order
  \(\ge1\), while the algebraic defect \((EE^T-\mathbb I)\) of 4.2-4.4 is
  jet-free. By the jet-degree separation of 4.4, no derivative dressing can
  cancel the defect; and where (P) fails, the dressing adds a non-\(K\)
  second-order term that does not cancel the defect either (it is not of
  potential type). The honest record: the dressing is redundant-or-irrelevant,
  never defect-cancelling, within the class.

### 4.6 Relation to item 233: quotable record vs new content

Item 233 (proposal-r2, accepted as-is) established: (1) the six-item
derivability inventory (eq:Phi-eom \(\Theta\)-free; the
`S_matter`/`eq:Smatrix` placeholder unspecified; the cubic term pure
\(\hat X\); the vacuum representative assumed; the dictionary assumed;
\(\Theta\) hand-chosen); (2) the generic exclusion (the displayed iff:
\(e^Te=\mathbb I\) on the vacuum manifold iff \(\hat\omega^2=-\mathbb I\),
codimension 4 in the 6-dimensional bivector space); (3) the consequence
(route-(i) identification is not derivable from the displayed data). All
three are **quotable record** here; this package re-derives the displayed
iff independently (check A) but does not re-propose it.

New content of item 234 (not in item 233): the PDE-level **scaling lemma**
(4.2: alignment is not a universal solution of the forced coupled system;
weights \(\{-1,-3,-5\}\) under \(\Theta\)-scaling, \(\{+2,+2,+6\}\) under
\(\ell\)-scaling, top coefficients nonzero); the **\(\ell\)-tie cannot
repair** strengthening of route R2 (4.2 item 2); the **selection/energy
obstruction** (4.3: \(\Delta\ge0\) with equality exactly on the constant
subclass; non-constant pointwise-aligned conjugated families pay gradient
energy; background \(\Theta\) means nothing selects); the **grammar lemma**
(4.4: no coordinate \(\times\) internal invariant bridge in the displayed
grammar; the only bridge is the assumed frame-lock = item-233 input (d));
the **spectrum obstruction** (4.4: \(V(vE)=2U(m_1)+2U(m_2)\),
\(m_j=v^2\ell^4/\lambda_j^2\) doubly degenerate; criticality forces
\(f(m_1)+f(m_2)=0\), \(f=mU'\), which for arbitrary background \(\Theta\)
pins \(U\) constant and for fixed \(\Theta\) selects \(\Theta\) onto a
special eigenvalue curve); the **vanishing dressings**
(4.5: E1 identically zero; E2 redundant-or-irrelevant); and the
**coupling inventory** (4.1: every manuscript-contemplated matrix-motivated
leading coupling reduces to the forced system, contains no \(\Phi\), or
vanishes).

### 4.7 Ranked fork menu after the bounded negative (directive 2026-11-20)

The no-go is a fork. Ranked derivation-first (positive-aimed for the named
missing step first; same-no-go-expected avenues at the bottom, not proposed
while anything positive-aimed is open). The named missing step for route-(i)
is item-233 input (d): the basis identification / frame-lock bridge.

- **F1 (first, positive-aimed): R3 / D1 chain - derive the frame-lock.**
  The grammar lemma (4.4) shows the frame-lock is the *only* bridge in the
  displayed grammar and that no matter coupling within the class can create
  it; therefore the identification data must come from a theorem about the
  basis identification itself, not from a coupling. This is item-233 route
  R3, now the top avenue: R1 (this package) is exhausted within the class,
  so the remaining positive-aimed route to the named step is the D1 chain's
  locked-frame structures (items 059, 114-122, 126). Gating (unchanged from
  item 233, src: frontier `D1.locked-frame-dictionary-independence`): the
  accepted D1 record is bounded by compact toy hypotheses (item 059:
  noncompact SO(3,1) not established) and the queued avenue-2 verification
  stays gated on the chain-7 author-park. Item 234's contribution to F1:
  the grammar lemma localizes exactly what a successful frame-lock theorem
  must supply (a coordinate-index-to-internal-index identification derived
  from condensate data), and the scaling lemma shows what it must NOT do
  (any bridge that still leaves \(R\not\equiv0\) cannot yield universal
  alignment - the bridge and the subclass condition \(\hat\omega^2=-\mathbb
  I\) are both needed, or the bridge must come with a defect-cancelling
  mechanism, which 4.4 rules out in class).
- **F2 (necessary but not sufficient, sharpened): R2 - derived scale tie.**
  Unchanged role (derivation-grade input the identification consumes) with
  the item-234 strengthening: 4.2 item 2 proves no constant-\(\ell\)
  rescaling can make the alignment residual an identity and that for
  generic background \(\Theta\) no \(\ell(x)\neq0\) makes the defect
  vanish, so R2 alone can never reach the identification. Not a standalone
  next package.
- **F3 (leads, bottom of the positive list): out-of-class computations.**
  Moyal corrections at the cutoff (appH L5113-5116), fermionic /
  additional-scalar determinants (L5253-5254), dynamical operator-\(\Theta\)
  (ch03 L112-114). These are the only remaining in-principle mechanisms that
  could deform the algebraic defect. Item 234 constrains any such success:
  by 4.4's jet-degree separation and spectrum obstruction, an out-of-class
  positive result must supply (i) a bridge violating the displayed
  coordinate/internal grammar (new structure), or (ii) a potential
  deformation evading the spectrum obstruction (N') - which within the
  invariant family means making \(\Theta\) itself selected (out of class),
  or (iii) genuine cutoff dynamics beyond the displayed operator content. Expensive; the
  plausible outcome is the same bounded no-go in a further named class
  (item-233 R4's structural-exclusion argument applies to the mechanism),
  so per the directive these are recorded, not proposed.
- **F4 (record only, bottom): R4 - wider-class mapping.** Item-233 R4
  unchanged (complex locked block, \(\eta\) internal contraction, \(D\ge4\)
  embeddings, Euclidean-complex-structure escape), now with item 234's
  constraints F3(i)-(iii) as the acceptance criteria any extension must
  meet to be positive rather than a re-run of the same exclusion.

**Upstream gating note (transfers).** Problem A's Missing step (modular
identification, appH L2190-2197) is upstream-blocked independently of this
edge; none of F1-F3 touches it. The finding that transfers upward is the
grammar lemma itself: the displayed \(\Phi\) dynamics is \(\Theta\)-free and
the only bridge is the assumed dictionary - the same fact that keeps
`ass:dictionary` an assumption for the modular identification (item 233's
note, now sharpened: no matter-sector coupling in the displayed grammar can
repair it either). Any positive result here remains downstream of the ch17
L671-676 gate: DERIVED status for B or F requires Problem A first.

### 4.8 Comparison with the original target

The dispatch's original target: supply the missing data (a matrix-motivated
matter coupling) and derive either alignment or a deformed vacuum manifold
evading the \(e^Te=\mathbb I\) obstruction. Result: within the class of
matrix-motivated leading-order couplings the data does not exist (4.1
inventory: every candidate reduces to the forced system, contains no
\(\Phi\), or vanishes); the alignment is not a universal solution of the
forced coupled system (4.2 scaling lemma); no selection mechanism operates
on background \(\Theta\) (4.3); and the deformation branch is obstructed
twice over within the class (4.4 grammar + spectrum obstruction). The target remains
OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL - unchanged. The gap has been
*narrowed*, not closed: the missing ingredient is now localized to the
frame-lock bridge itself (item-233 input (d), route F1), with the
matter-coupling route exhausted within its class and the out-of-class
mechanisms constrained by F3(i)-(iii). Per the directive, the bounded
negative is recorded with the ranked menu above; disposition RECORD-ONLY
(precedent: items 231, 233).

## Claim classification

**Established (identity/derivation, within the stated class):**
1. Re-verification of the displayed iff (appH L5272): \(EE^T+\Omega^2=0\)
   exactly; \(\Phi=vE\) on the `eq:V` vacuum manifold iff
   \((\Theta/\ell^2)^2=-\mathbb I\) (check A; independent re-verification of
   item-233 check B, quotable record).
2. Coupling inventory 4.1 (M1-M4): every manuscript-contemplated
   matrix-motivated leading-order coupling reduces to the forced system
   (kinetic + `eq:V`-type potential), contains no \(\Phi\), or is a
   higher-derivative operator - bounded by the displayed class.
3. E1 (4.5): \(\operatorname{Tr}(\Phi^\dagger[\hat X_\mu,\hat
   X^\mu]\Phi)\equiv0\) exactly (antisymmetric \(\times\) symmetric).
4. E2a (4.5): the double-commutator Poisson limit has principal symbol
   \(-K\) (\(c_2=-K^{22}\), verified symbolically on generic \(\Theta\)).
5. Scaling lemma (4.2): weight supports \(\{-1,-3,-5\}\) under
   \(\Theta\mapsto s\Theta\) (\(\rho\)-multiplied \(K\)-reading form;
   conclusion reading-invariant), \(\{+2,+2,+6\}\) under \(\ell\mapsto s\ell\)
   (\(s\) constant), top coefficients nonzero as polynomials; hence
   \(R\not\equiv0\) and no constant-\(\ell\) rescaling repairs it; the
   field-dependent-\(\ell(x)\) case: the defect vanishes pointwise only
   where \(\lambda_1^2=\lambda_2^2=\ell^4\), unachievable for generic
   background \(\Theta\) (4.2 item 2) (main-script check B1 PASS in the
   recorded run v4; the
   weight algebra is independently verified at exact rational samples by
   `verify234_r1_b1frac.py` - recorded PASS, 29 checks, exit 0).
6. Grammar lemma (4.4): the displayed index grammar contains no invariant
   contracting coordinate with internal indices; the only bridge is the
   assumed frame-lock (class statement about the displayed grammar; verified
   by inspection of `def:matrix-coords-ext`, `eq:Phi-eom`, `eq:V`,
   `ass:dictionary`, ch03 L166-170, L259-260, ch04 L75-159).
7. Spectrum obstruction (4.4): \(V(vE)=2U(m_1)+2U(m_2)\),
   \(m_j=v^2\ell^4/\lambda_j^2\) (eigenvalues of real antisymmetric
   \(\Theta\) come in \(\pm i\lambda_j\) pairs; \(EE^T=-\Omega^2\));
   criticality forces \(f(m_1)+f(m_2)=0\), \(f=mU'\), which for arbitrary
   background \(\Theta\) pins \(U\) constant (established derivation;
   check E2d, seeds 41-43, verifies the supplementary generic
   non-normality/non-proportionality of the coframe Gram matrices).
8. Jet-degree separation (4.4): the algebraic defect is jet-free;
   derivative couplings cannot cancel it within the class (structural).
9. Energy/selection (4.3): \(\Delta\ge0\) with equality iff \(\partial\Theta
   =0\) and \((\Theta/\ell^2)^2=-\mathbb I\) pointwise; conjugated
   non-constant pointwise-aligned families pay strict gradient energy
   (check D).
10. E2b/E2c (4.5): \(T+\rho L_\Theta E=0\) exactly on the C2 family
    (mechanism: \(\rho^2K^{22}=1/a^2\) constant; \(c_2=-K^{22}\);
    \(c_1=-\tfrac12\partial_2K^{22}\)); proportionality fails on generic
    families (checks E2b/E2c - PASS in the recorded main-script run v4;
    E2b/E2c are exact-rational family evaluations).

**Conditional (exact hypothesis class):** the headline bounded negative -
"no matrix-motivated leading-order matter coupling within the displayed
class derives the alignment (A), and no invariant-polynomial deformation of
the `eq:V` vacuum manifold within the displayed grammar makes (A) its
vacuum" - is conditional on: leading Poisson order; \(c\)-number background
\(\Theta\) (ch03 L112-114); the forced kinetic transfer (item-127 no-go
class, ch03 L362); `eq:V`-type internal-invariant algebraic potential;
delta/\(\eta\) internal contraction grammar; 4 coordinates; no fermionic
determinant, no Moyal corrections at the cutoff, no dynamical operator
\(\Theta\) (all out-of-class per appH L5113-5116, L5253-5254). Outside
this class nothing is claimed.

**Input (displayed record, not derived here):** the ansatz (A) as the
reading of appH L5272; the forced leading system (kinetic transfer +
`eq:V`); \(\Theta\) as background data; the Euclidean-section convention
(appH L5117-5118).

**Conjecture/mechanism (routing, no result claimed):** F3(i)-(iii)
(4.7) - what an out-of-class positive result would have to supply; the
expectation that out-of-class computations reproduce the same bounded
no-go in further named classes.

**Unresolved:** the exact description of the alignment subvariety
\(R=0\) beyond the item-233 subclass (not needed for the target); the
noncompact D1 extension (gating F1); out-of-class dynamics (F3).

## Proposed changes

**No `chapters/` payload.** Disposition RECORD-ONLY (precedent: items 231,
233 - bounded negatives are recorded in `reports/ledger.md` by the
orchestrator, not integrated as manuscript text). The result is a bounded
no-go with a fork menu; there is no conditional paragraph, lemma or
missing-step statement that the current manuscript text needs, because
appH L5152-5155 already records the identification as "not derived" and
item-233's accepted record already carries the inventory and the displayed
iff. Adding anything to `chapters/` would either duplicate item 233 or
overstate.

**No stale passages identified.** The passages this package relies on
(appH L5098-5172, L5240-5294; ch03 L96-369; ch04 L75-159; ch17 L671-676)
remain accurate as they stand: the identification is still recorded as not
derived, Problem A still OPEN/CRITICAL PATH/PROGRAMME CONDITIONAL, the
A-gate unchanged. Nothing in the current tree contradicts the new findings.

**Record for `reports/ledger.md` (orchestrator/integrator to append; I do
not write there).** Suggested content, following the item-233 entry format:

```text
## 234 - A coframe/matter-coupling alignment (route R1 of item 233): bounded negative
Claim: within the displayed class (leading Poisson order, c-number
background Theta, forced kinetic transfer per the item-127 no-go, eq:V-type
internal-invariant potential, delta/eta contraction grammar), (i) every
matrix-motivated leading matter coupling reduces to the forced system,
contains no Phi, or vanishes (inventory M1-M4; E1 Casimir dressing
identically zero; E2 double-commutator dressing differential with symbol
-K, family-proportional to the kinetic residual on the C2 Jacobi family,
not proportional generically); (ii) the alignment ansatz Phi = v e(Theta/l^2)
is not a universal solution of the forced coupled system (scaling lemma:
residual weights {-1,-3,-5} under Theta -> s Theta, {+2,+2,+6} under
l -> s l (s constant), top coefficients nonzero; no constant-l
rescaling balances the residual, and for generic background Theta the
pointwise defect condition (Theta/l^2)^2 = -I is unachievable for any
l(x) != 0, so no field-dependent l(x) repairs the subclass
obstruction);
(iii) nothing selects the aligned member (Euclidean energy difference >= 0
with equality exactly on the constant item-233 subclass; non-constant
pointwise-aligned conjugated families pay gradient energy; Theta is
background data); (iv) the deformed-vacuum branch is obstructed (grammar
lemma: no coordinate x internal invariant bridge exists in the displayed
grammar - the only bridge is the assumed frame-lock = item-233 input (d);
spectrum obstruction: V(vE) = 2U(m_1) + 2U(m_2), m_j = v^2 l^4 / lambda_j^2,
algebraic criticality forces f(m_1) + f(m_2) = 0 with f = m U'(m), which for
arbitrary background Theta pins U constant and for fixed Theta selects
Theta onto a special eigenvalue curve (dynamical-Theta, out of class);
jet-degree separation). Exact hypothesis
class as in proposal-r1.md Sec. Claim classification. Non-extension list:
Moyal corrections at the cutoff, fermionic/additional-scalar determinants,
dynamical operator-Theta, Phi-a connection vertices, ad-hoc non-grammar
couplings (phenomenological input, not derivation-grade).
Fork menu (ranked): F1 = R3/D1 derived frame-lock (top positive-aimed;
grammar lemma localizes the required theorem; gated on the D1
noncompactness open point and chain-7 author-park); F2 = R2 scale tie
(necessary, now proven insufficient alone); F3 = out-of-class computations
(leads; acceptance constraints F3(i)-(iii)); F4 = R4 wider-class mapping
(record-only bottom). Upstream transfer: the grammar lemma sharpens item
233's note - ass:dictionary's assumed bridge cannot be repaired by any
matter-sector coupling in the displayed grammar, so the modular
identification's dependence on the dictionary stands.
Milestone: routine per the proposal's assessment (trigger 2 arguable in
bounded form - the exclusion is class-bounded and item 233's comparable
bounded negative was assessed none; the gatekeeper decides). Disposition:
RECORD-ONLY. Verification: proposals/234-a-coframe-matter-coupling-alignment/
verify234_r1.py (checks A-F, exit 0 iff all pass; check_B1 optimized to
cancel tactics 2026-12-18, original bytes in verify234_r1_r1orig.py.bak)
and verify234_r1_b1frac.py (fast exact-rational weight-algebra verification,
B1FRAC PASS). appH pin at dispatch: sha1
969868f3808857c3351b1ffa0e6d761311bc0b44, 1353883 B, 6778 lines (unchanged
during the package).
```

**Frontier note (orchestrator, not mine to edit):** edge
`A.coframe-matter-coupling-alignment` should move from `untried` to
attempted-with-bounded-negative (prior_attempts gains item 234), and the
rank of `D1.locked-frame-dictionary-independence` / the F1 avenue rises
accordingly, per the derivation-first directive.

## Verification scripts

**`proposals/234-a-coframe-matter-coupling-alignment/verify234_r1.py`**
(single self-contained sympy script; checks A-F, exact rational/symbolic
arithmetic, off-default parameters, several random seeds, two positive
controls). What each check establishes:

- **A** - re-verification of the displayed iff: \(EE^T+\Omega^2=0\) on
  random rational antisymmetric \(\Theta\) (delta contraction of the frame
  index); subclass positive control \(EE^T=\mathbb I\) on
  \((\Theta/\ell^2)^2=-\mathbb I\); generic teeth (\(EE^T\neq\mathbb I\)
  off-subclass).
- **F** - convention pinning against the displayed record: \(K=\Theta^T\eta
  \Theta\); \(\operatorname{Pf}^2=\det\); the primary identities
  \(G:=E\eta E^T=\ell^4K^{-1}\) and \(E^T\eta E=\ell^4\eta K^{-1}\eta=\eta
  G\eta\) at two \(\ell\) values; the displayed coframe condition
  \((E\eta)^T=-E\eta\) (\(\eta_{AB}e^B{}_\mu\) antisymmetric in
  \((A,\mu)\)); and the item-008 reflection form \(G=\ell^4K^{-1}=\mathbb
  I-2nn^T\), \(n=-\hat\omega e_0\) a spatial unit vector with \(Gn=-n\), on
  the complex-structure subclass. (First-version bug, fixed before the
  recorded run: the original F compared \(K^{-1}\) against the reflection
  form and \(E^T\eta E\) against \(K^{-1}\) / \(\eta K^{-1}\eta\), each
  missing the \(\ell^4\) factor; its two FAILs were check-code convention
  bugs, not mathematical failures - Run record below.)
- **B1** - the scaling lemma (4.2): full 90-symbol jet construction
  (\(\Theta\) entries + first derivatives), the identity
  \(R(s\Theta)=s^{-1}T+(\lambda v^2/2)(s^{-5}\rho\,EEE^T-s^{-3}\rho E)\)
  verified entrywise by exact `cancel` (16 entries), nonzero top
  coefficients via the small-determinant closed form
  \(\det(\rho\,E\,E\,E^T)=\rho^4\det(E)^3=-\ell^{24}/\operatorname{Pf}^{10}
  \neq0\) and the analogous \(\ell\)-top check; plus the \(\ell\)-identity
  \(R(s\ell)=s^2T+(\lambda v^2/2)\rho(s^6EE^TE-s^2E)\) entrywise.
- **C** - residual at the ansatz: C1 constant generic \(\Theta\) (\(R\neq0\),
  kinetic vanishes, defect survives); C2 the Jacobi-satisfying unimodular
  non-constant family \(\Theta^{01}=a\), \(\Theta^{23}=b_0+b_1x^2\) (x the
  single coordinate; Jacobi, unimodularity, \(\operatorname{Pf}\neq0\) all
  verified in-script; \(R\neq0\) at points \(0,1,-2,3/2\), off-default and
  alternative parameters); C3 generic polynomial perturbations; CONTROL
  constant subclass member (\(R=0\) exactly).
- **D** - energy/selection (4.3): \(K_E\) positive definite via exact
  Sylvester minors on a generic rational \(\Theta\)
  (\(\operatorname{Pf}=13/12\)); eigenvalue multiplicities even - the
  double degeneracy \(\lambda_1^2,\lambda_1^2,\lambda_2^2,\lambda_2^2\)
  forced by \(\Theta\)'s \(\pm i\lambda_j\) spectrum (\(K_E=-\Theta^2\));
  \(K_E^{22}>0\); teeth: degenerate \(\Theta\)
  (\(\operatorname{Pf}=0\)) has rank-2 \(K_E\) with 2-dimensional kernel.
  (First-version bug, fixed before the recorded run: the original D
  demanded *distinct* eigenvalues, which is unsatisfiable for every
  antisymmetric \(\Theta\); its FAIL was a check-code bug, not mathematics
  - Run record below.)  Constant generic \(\Delta>0\); C2-family samples
  \(\Delta>0\); conjugated complex
  structure \(\mathrm{Rot}(\theta)\hat J\mathrm{Rot}(\theta)^T\) (J^2=-I
  verified; \(\operatorname{Pf}\Theta=\ell^4\operatorname{Pf}\hat J\)
  constant, evaluated at \(\ell=2\) giving 16): \(\Delta>0\) numerically at
  samples
  (transcendental entries: `sp.N` positivity with structural note);
  CONTROL constant subclass \(\Delta=0\); \(dE\neq0\) / \(dE=0\) samples.
- **E** - dressings (4.5): E1 \(\operatorname{Tr}(\eta\Theta)=0\) random +
  symbolic; E2a \(c_2=-K^{22}\) family + symbolic; E2b \(\rho^2K^{22}=1/a^2\)
  and \(T+\rho L_\Theta E=0\) on C2; E2c \(T+\rho L_\Theta E\neq0\) generic
  family (symbolic + numeric); E2d \([E,EE^T]\neq0\), \(EE^T\not\propto
  E^TE\) on seeds 41-43; CONTROL subclass \(EE^T=\mathbb I\).

**Reproduction pack.**
- Command (repo root): `python proposals/234-a-coframe-matter-coupling-alignment/verify234_r1.py`
- Interpreter: Python 3.11.9, sympy 1.14.0 (as used for this package).
- Expected invariant output: final line `ALL CHECKS PASS`, exit code 0.
  Any failure prints `FAILURES (n):` plus the failed check names and exits
  1. The check names above are the invariants; the positive controls
  (subclass \(R=0\), \(\Delta=0\), \(EE^T=\mathbb I\)) must pass - they are
  the teeth proving the generic checks are not vacuous.
- Expected run time: B1 (90-symbol exact jet construction + entrywise
  `cancel`) dominates (~100 min for the full script, observed in run
  (3)); see the run record below.
- Saved output: `verify234_r1_output_v4.txt` in this folder (full stdout of
  the recorded run with the final script bytes: `ALL CHECKS PASS`, 59
  `[PASS]` lines, exit 0). Earlier runs are kept as
  records: `verify234_r1_output_v3.txt` (55 PASS + the one `check_D` FAIL
  - the diagnosed check-code bug, not mathematics),
  `verify234_r1_output_v2.txt` (the two `check_F` FAILs - same status),
  `verify234_r1_output.txt` (empty file of the abandoned simplify-based
  run).

**Addendum script** `verify234_r1_addendum.py` (same folder): the
reading-invariance identities of 4.2 - \(G=\ell^4K^{-1}\),
\(\det G=-\ell^{16}/\operatorname{Pf}^4\),
\(\sqrt{|g^{(0)}|}\,g^{(0)\mu\nu}=\ell^4\rho^2K^{\mu\nu}\), and the scaling
weights (\(e\to s^{-1}e\), \(K\to s^2K\), \(\rho|\operatorname{Pf}|\)
invariant, \(\rho K e\) weight \(-1\), \(\ell^4\rho^2K\) weight \(-2\)) on
one random rational \(\Theta\) with \(\ell=3/2\). Command:
`python proposals/234-a-coframe-matter-coupling-alignment/verify234_r1_addendum.py`;
expected invariant: eight `True` lines, final line `ADDENDUM PASS`, exit 0
(recorded run: PASS, 2026-12-18). Kept separate from the main script so the
saved main-run output corresponds byte-for-byte to the main script.

**Fast standalone script** `verify234_r1_b1frac.py` (same folder; pure
`fractions.Fraction`, no sympy, runs in ~2 s): transcribes `build_jets`
definition-for-definition and verifies, at exact rational samples of the
full 6-dimensional jet data, the weight supports and teeth of 4.2 -
\(\Theta\)-scaling model \(s^{-1}A+s^{-3}B+s^{-5}C\) fitted at
\(s=1,2,3\) with exact consistency at \(s=1/2,5\) (4 generic seeds; the
consistency kills any extra weight), \(\ell\)-scaling model
\(s^2A_2+s^6C_6\) fitted at \(s=1,2\), consistent at \(s=3,1/2,5\)
(3 seeds), teeth \(C_5\neq0\), \(C_6\neq0\), and structural controls
(subclass member \(\Theta=25\hat J\), \(\ell=5\): \(R(1)=0\) exactly,
\(A=0\), \(B=-C\) all entries; \(\ell\)-control \(A_2+C_6=0\) all entries).
Transcription guards G1-G3 re-verify the check-A/F identities on samples
(\(EE^T+\Omega^2=0\); \(K\) symmetric; \(\operatorname{Pf}^2=\det\Theta\)).
Command: `python proposals/234-a-coframe-matter-coupling-alignment/verify234_r1_b1frac.py`;
expected invariant: 29 `[ok]` lines, final line `B1FRAC PASS`, exit 0.
Recorded run 2026-12-18: PASS in 1.6 s (output
`verify234_r1_b1frac_output.txt`). The first run of this script failed one
control check due to a variable-rebinding bug in the script itself (the
control block reused a loop-rebound sample); the check had teeth, the bug
was fixed (dedicated control variable) and the control strengthened to all
entries.

**Standalone check-F runner** `verify234_r1_checkF_only.py` (same folder):
imports `verify234_r1` and runs only the fixed `check_F` (main is
`__name__`-guarded, so the import is cheap). Command:
`python proposals/234-a-coframe-matter-coupling-alignment/verify234_r1_checkF_only.py`;
expected invariant: 11 `[PASS]` lines, `FAILURES: []`, exit 0 (recorded
run 2026-12-18: PASS, output `verify234_r1_checkF_only_output.txt`). This
lets the gatekeeper verify the check-F fix immediately, without the full
run's B1 wait.

**Standalone check-D runner** `verify234_r1_checkD_only.py` (same
folder): same pattern for the fixed `check_D`. Command:
`python proposals/234-a-coframe-matter-coupling-alignment/verify234_r1_checkD_only.py`;
expected invariant: 12 `[PASS]` lines, `FAILURES: []`, exit 0 (recorded
run 2026-12-18: PASS, output `verify234_r1_checkD_only_output.txt`).

**Run record (main script).** Four runs, in order. (1) The originally
launched simplify-based run (background job bu2a5ar2b, started 00:40) did
not complete within 40 minutes (B1's full-`simplify`/`Poly`/`factor`
tactics on 90-symbol rational matrices; buffered output stayed empty) and
was terminated as superseded; its empty output file
`verify234_r1_output.txt` is kept as the record of the abandoned run.
`check_B1` was then optimized (per-entry `sp.cancel`; small-determinant
teeth; the Poly power-scan dropped - the identity establishes the weight
support and `b1frac` verifies it by sampling); original bytes preserved as
`verify234_r1_r1orig.py.bak` (sha1
`a6aae1b0f13c4cae2d0259c42f2729c861024a4f`, identical to the pre-edit
file). (2) The optimized run (job birssp312, unbuffered, output
`verify234_r1_output_v2.txt`; script sha1
`6989f666a9ec80166c418cbf5fb34472646702db`, preserved as
`verify234_r1_prefF.py.bak`) reached check F at 01:17 and printed two F
FAILs. Diagnosis: both were convention bugs in the check code, not
mathematical failures - the first-version F compared \(K^{-1}\) against
the reflection form and \(E^T\eta E\) against \(K^{-1}\) /
\(\eta K^{-1}\eta\), each missing the \(\ell^4\) factor of the primary
identities \(G=E\eta E^T=\ell^4K^{-1}\) and \(E^T\eta E=\ell^4\eta
K^{-1}\eta\) (re-derived by hand and confirmed on random rational
\(\Theta\) at \(\ell=2,3/2\) and on the subclass; the reflection form
itself is true: on \(\Theta=\ell^2J\), \(J^2=-\mathbb I\),
\(G=\ell^4K^{-1}=\mathbb I-2nn^T\) with \(n=-\hat\omega e_0\); provenance:
item 008's \(G=e^T\eta e\) with \(e=\eta^{-1}\hat\omega\) is the same
object as \(E\eta E^T\)). The job was terminated (PID 10460) before B1
completed. (3) `check_F` was fixed (primary identities at \(\ell=2,3/2\);
the displayed coframe antisymmetry condition \((E\eta)^T=-E\eta\); the
subclass reflection with the \(\ell^4\) factor and \(Gn=-n\)); the fixed
`check_F` passes standalone 11/11 (runner `verify234_r1_checkF_only.py`,
output saved). Run (3) itself (job brd4j4s4j; script sha1
`6194449d9a39be8f20cde59afbf96ce899faad68`, these bytes preserved as
`verify234_r1_preD.py.bak`) ran to completion, 01:28-03:08 (~100 min, B1
dominating): 55 PASS and one FAIL - `D: K_E positive definite` with
multiplicities [2, 2]. Diagnosis: a second check-code bug, not
mathematics - the first-version D demanded *distinct* eigenvalues
(`all(multiplicity == 1)`), which is unsatisfiable for every real
antisymmetric \(4\times4\ \Theta\): its eigenvalues \(\pm i\lambda_1\),
\(\pm i\lambda_2\) force \(K_E=-\Theta^2\) to have
\(\lambda_1^2,\lambda_1^2,\lambda_2^2,\lambda_2^2\), always doubly
degenerate. \(K_E\) for the test \(\Theta\) is positive definite
(\(\operatorname{Pf}=13/12\neq0\); Sylvester minors
\(14,\,271/18,\,1183/192,\,28561/20736\), all positive). `check_D` was
fixed to test exact positive definiteness (Sylvester minors), to pin the
even-multiplicity structure as the structural fact it is, to test
\(K_E^{22}>0\) (the entry entering \(\Delta\)'s gradient term), and to add
a teeth case (degenerate \(\Theta\), \(\operatorname{Pf}=0\): rank-2
\(K_E\), 2-dimensional kernel); the fixed `check_D` passes standalone
12/12. (4) The recorded run with the final bytes (script sha1
`ef627cb8267c1b54b25206f17dea6938dc0bdf3d`; job bxolgn4bs, unbuffered,
output `verify234_r1_output_v4.txt`) completed at 04:51 (~100 min, B1
dominating; launched ~03:10 after the check-D fix): `ALL CHECKS PASS`,
59 `[PASS]` lines, zero FAIL, exit 0. A gatekeeper re-run of the current
bytes must reproduce this; checks A, C, D, E, F are fast (exact rational
arithmetic on single-variable families; the standalone runners cover the
two fixed checks without the B1 wait).

## Decisions Taken

1. **Coupling strategy: inventory, not invention.** I enumerated the
   couplings the manuscript itself contemplates (M1-M4) instead of
   specifying a new coupling designed to force alignment. Reason: the
   dispatch constraint (a coupling chosen to force the conclusion is
   phenomenological input, not derivation-grade), and the grammar lemma
   (4.4) shows no displayed-grammar coupling can create the needed bridge
   anyway. Rejected alternative: proposing a star-product Yukawa-type term
   with an ad-hoc coordinate bridge - this would smuggle the identification
   in as input and violate the emergent-spacetime rule's spirit.
2. **Family choice for residual evaluation.** The evaluated non-constant
   family is the Jacobi-satisfying, unimodular displayed-type family
   \(\Theta^{01}=a\), \(\Theta^{23}=b_0+b_1x^2\) (C2), not an arbitrary
   one. Reason: the negative must not be attributable to inadmissible
   \(\Theta\) data; universality is carried by the symbolic B1 jet
   construction on the full 6-dimensional antisymmetric space instead.
3. **E2 proportionality recorded as a refinement, not suppressed.** The
   hand-derivation found \(T+\rho L_\Theta E=0\) exactly on C2 (E2b),
   contrary to the initially planned assertion direction. Decision: record
   it honestly as a new finding about the dictionary's matching condition
   (the natural adjoint dressing is redundant with the forced kinetic
   transfer wherever \(\rho^2K^{22}\) is constant), and close the positive
   branch via jet-degree separation (the defect is jet-free). Rejected
   alternatives: dropping E2 (loses a real finding relevant to the D chain);
   claiming it reopens alignment (false - the algebraic defect survives).
4. **\(\ell(x)\) claim scoped.** The R2-strengthening is stated as:
   constant-\(\ell\) weight mismatch (verified, B2) plus the pointwise
   statement that the defect vanishes only where
   \(\lambda_1(x)^2=\lambda_2(x)^2=\ell(x)^4\), unachievable for generic
   background \(\Theta\) for any \(\ell(x)\neq0\). I did not claim "no
   smooth \(\ell(x)\) can ever cancel \(R\)" as a PDE-level theorem (the
   pointwise kinetic-defect balance for a specific non-constant
   \(\ell(x)\) on a specific background is not resolved beyond the weight
   argument). An earlier draft phrased this as "the defect's vanishing
   locus is \(\ell\)-independent"; that phrasing was wrong (the locus in
   \(\Theta\)-space moves with \(\ell\)) and was corrected before
   submission.
5. **Disposition RECORD-ONLY, no `chapters/` payload.** Precedent: items
   231, 233. appH L5152-5155 already records the identification as not
   derived; adding manuscript text would duplicate item 233 or overstate.
6. **Fork ranking: F1 (R3/D1 frame-lock) first despite its gate.** Reason:
   R1 (this package) is exhausted within its class, and the grammar lemma
   promotes the frame-lock to the only bridge in the displayed grammar, so
   a successful frame-lock theorem is the remaining positive-aimed route to
   the named missing step. Rejected alternative: ranking the out-of-class
   computations (F3) first as "the last deformation mechanisms" - per the
   derivation-first directive their plausible outcome is the same bounded
   no-go in further named classes, and their success would itself require
   new structure beyond the displayed grammar.
7. **Addendum script kept separate** from `verify234_r1.py` so the saved
   main-run output corresponds byte-for-byte to the main script (the
   addendum was developed after the main run was launched).
8. **Check-B1 optimization and run management (mid-package, recorded).**
   The simplify-based main run did not complete within 40 minutes; B1 was
   re-tacticed (per-entry `sp.cancel`, small-determinant teeth, Poly
   power-scan dropped - support now established by the identity plus the
   b1frac sampling verification). Original bytes preserved
   (`verify234_r1_r1orig.py.bak`, sha1 `a6aae1b0...`), the abandoned run's
   empty output kept, the optimized run launched unbuffered. A sympy-based
   fast variant (`b1fast`) was attempted, exceeded 280 s, and was deleted
   as superseded by the pure-`Fraction` `b1frac` script (1.6 s, PASS).
   Rationale: the gatekeeper must get a runnable verification within a
   normal timeout; check semantics are unchanged (same identities, same
   teeth).
9. **Normality sketch superseded by the spectrum argument (self-correction
   during QA).** The initial drafting of 4.4 derived the deformed-vacuum
   obstruction via a proportionality condition \(EE^T=-\kappa E^TE\) forcing
   normality; on re-derivation that step was not supportable as written
   (the gradient-trace condition alone does not yield the matrix
   proportionality). Decision: replace it with the eigenvalue/spectrum
   argument (N)/(N') of 4.4 - \(V(vE)=2U(m_1)+2U(m_2)\) with
   \(m_j=v^2\ell^4/\lambda_j^2\) (real antisymmetric \(\Theta\) has
   \(\pm i\lambda_j\) eigenvalues; \(EE^T=-\Omega^2\); \(J^2=-\mathbb I\)) -
   whose necessary scalar criticality condition \(f(m_1)+f(m_2)=0\) is a
   clean derivation for the displayed invariant family. The E2d script
   checks are retained as supplementary genericity data (non-normality of
   the coframe Gram matrices), repositioned as such. Rejected alternative:
   keeping the (N) route with a hand-wave - violates the support standard.
10. **Check-code bug fixes F and D (mid-package, recorded).** The recorded
    run surfaced two FAILs that were bugs in the check code, not in the
    mathematics: (i) `check_F` compared \(K^{-1}\) against the reflection
    form and \(E^T\eta E\) against \(K^{-1}\) / \(\eta K^{-1}\eta\), each
    missing the \(\ell^4\) factor - the identities \(G=E\eta E^T=\ell^4
    K^{-1}\), \(E^T\eta E=\ell^4\eta K^{-1}\eta\) and the item-008 subclass
    reflection form are all true, now tested directly (plus the displayed
    coframe condition \((E\eta)^T=-E\eta\)); (ii) `check_D` demanded
    *distinct* eigenvalues of \(K_E\), which is unsatisfiable for every
    real antisymmetric \(\Theta\) (spectrum \(\pm i\lambda_j\) forces
    double degeneracy of \(K_E=-\Theta^2\)'s eigenvalues) - replaced by
    exact Sylvester positivity, the even-multiplicity structural pin,
    \(K_E^{22}>0\), and a degenerate-\(\Theta\) teeth case. Decision: fix
    the checks and re-run, never weaken a claim to accommodate a buggy
    check; every pre-fix byte set preserved (`.bak` chain in the Run
    record); standalone runners added so the gatekeeper can verify each
    fix without the ~100-min B1 wait. No manuscript-facing claim in this
    package depended on the buggy check formulations.

## Milestone assessment

**Routine** (my assessment; the gatekeeper decides), with trigger 2 flagged
as arguable in bounded form:

- Trigger 1 (derives an important remaining step): does not fire - no
  frame-lock derivation, no alignment lemma; Problem A stays OPEN.
- Trigger 2 (new no-go ruling out a class of routes the manuscript keeps
  open): arguable. The package rules out, within an exactly named class
  (Claim classification, "Conditional"), the route the frontier had queued
  as rank-1 positive-aimed (matter-coupling alignment, item-233 R1).
  Against firing: the exclusion is class-bounded (F3 out-of-class
  mechanisms remain open); the manuscript itself keeps no explicit
  matter-coupling route open (appH records the identification as "not
  derived", item-233's accepted record already carries the inventory); and
  item 233's comparable bounded negative was assessed milestone none. If
  the gatekeeper reads trigger 2 as covering routes the research programme
  keeps open (frontier edges included), trigger 2 fires in bounded form.
- Trigger 3 (a merged/accepted claim is wrong): does not fire - nothing in
  the accepted record is contradicted; the E2b proportionality is a new
  finding, not a correction.
- Triggers 4, 5: do not fire - no label change proposed, no structural
  change or scope change.

## Status-label recommendation

**None.** The critical-path set is re-derived from the current sources:
Chapter 17's matrix-derived completion criterion requires A, B, C, D1, E, F,
G-derived and N (H, I, J optional within their stated scopes; CLAUDE.md
rule 1, consistent with ch17-agenda.tex L660-689 and the problem-ledger
appendix). Problem A's live ledger label (appH L14-19, read for this
package): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived
label. Completion: PROGRAMME CONDITIONAL." This package changes nothing:
the alignment route is exhausted only within the displayed class, the
identification remains "not derived" (appH L5152-5155), and the A-gate
(ch17 L671-676) keeps any future positive PROGRAMME-CONDITIONAL. No
problem's status, priority or completion classification is affected; no
label edit is made in any LaTeX (this proposal has no LaTeX payload).

## Author decision needed

**None.** The one gating fact this package touches - the D1 chain's
noncompactness open point and the chain-7 author-park on
`D1.locked-frame-dictionary-independence` - is pre-existing (frontier
record, item 233 R3), not created here. If the orchestrator dispatches F1,
the existing park/queue state governs; no new author decision is required
by this package.

## Remaining open step

To close the original target (derive the route-(i) coframe identification,
appH L5152-5155), exactly one of the following is still needed - the
matter-coupling route (R1) is exhausted within its class:

1. **F1 (primary): a derived frame-lock / basis-identification theorem.**
   A theorem supplying the coordinate-index-to-internal-index identification
   from condensate/matrix data (replacing `ass:frame-lock` /
   `eq:vev-is-frame`'s assumed bridge), tied to \(\Theta\), with the
   noncompact SO(3,1) extension beyond the D1 chain's compact toy
   hypotheses (item 059 record). Per 4.4/4.7 it must supply exactly the
   bridge the grammar lemma shows is missing; per 4.2 the resulting
   identification must still land on the \(\hat\omega^2=-\mathbb I\)
   subclass or arrive with a defect-cancelling mechanism (ruled out in
   class by 4.4). Gated on the D1 open point / chain-7 park.
2. **F3 (alternative): an out-of-class positive mechanism** satisfying one
   of the acceptance constraints F3(i)-(iii) (bridge violating the
   displayed grammar; potential deformation evading the spectrum
   obstruction (N') - i.e. making \(\Theta\) itself selected, out of
   class; or genuine cutoff dynamics) - each would be a structural
   addition requiring its own justification path.
3. Separately and upstream: Problem A's Missing step (modular
   identification, appH L2190-2197) remains blocked and untouched by this
   edge; the grammar lemma sharpens (does not resolve) its dependence on
   `ass:dictionary`.

## Special instructions for the gatekeeper

- **Scope limit (do not let these be asserted):** the headline is a bounded
  negative within the exactly stated class (Claim classification,
  "Conditional"). It does NOT assert: alignment impossible in full NAMCG;
  the item-233 subclass is the unique alignment locus (only the checked
  families and the constant case are resolved; the full \(R=0\) subvariety
  is listed as unresolved); anything about fermionic determinants, Moyal
  corrections at the cutoff, dynamical operator-\(\Theta\), or the
  connection sector beyond "no \(\Phi\)-\(a\) vertex is named in the
  displayed record".
- **Not a repeat of item 233:** the new content is the PDE-level scaling
  lemma, the selection/energy layer, the grammar lemma, the spectrum
  obstruction, the vanishing dressings and the E2b proportionality
  refinement (4.6 lists the split precisely). Check A re-verifies the
  displayed iff independently; that is re-verification, not new
  construction.
- **Re-check:** the scaling-weight algebra (check B1 and its \(\ell\)-part
  B1l, plus the fast `b1frac` verification) including the
  reading-invariance paragraph (the \(\rho\)-multiplied numerator form,
  \(\mathcal O_s\) weight \(+1\), \(g^{(0)}\)-density weight \(-3\), cubic
  defect weight \(-5\) in every reading - addendum script); the E2b
  proportionality mechanism (\(\rho^2K^{22}=1/a^2\) constant on C2;
  \(c_2=-K^{22}\); \(c_1=-\tfrac12\partial_2 K^{22}\)); the spectrum
  obstruction (eigenvalues of \(EE^T=-\Omega^2\) are \(\ell^4/\lambda_j^2\)
  doubly degenerate; the trace-of-gradient necessary condition
  \(f(m_1)+f(m_2)=0\); the "arbitrary background \(\Theta\)" step uses
  \((m_1,m_2)\) ranging over \((0,\infty)^2\)); the energy equality condition
  (equality iff \(\partial\Theta=0\) and the pointwise subclass condition -
  confirm the "pointwise" reading is what check D verifies, not a global
  topological statement). The check-F convention identities (\(G=E\eta
  E^T=\ell^4K^{-1}\); \(E^T\eta E=\ell^4\eta K^{-1}\eta\); the subclass
  reflection form \(G=\mathbb I-2nn^T\), \(n=-\hat\omega e_0\)) were
  re-derived independently after the first-version check-code bug and
  should be re-checked as part of verifying the fix (Run record). Also
  re-check the \(K_E\) double-degeneracy structural fact: an antisymmetric
  \(\Theta\) has spectrum \(\pm i\lambda_j\), so \(K_E=-\Theta^2\) has
  even eigenvalue multiplicities - the first-version check-D bug inverted
  this into an unsatisfiable distinctness demand; the fixed check D pins
  it explicitly and tests positive definiteness by exact Sylvester
  minors instead.
- **Run record:** see the "Run record (main script)" subsection above.
  Runs (1)-(3): simplify-based terminated (empty output kept); pre-fix
  `check_F` printed two F FAILs (check-code convention bugs, missing
  \(\ell^4\) factors - the identities are all true); the F-fixed script
  (sha1 `6194449d9a39be8f20cde59afbf96ce899faad68`) completed 01:28-03:08
  with 55 PASS + one `check_D` FAIL - also a check-code bug: the first-
  version D demanded distinct eigenvalues, unsatisfiable because
  \(K_E=-\Theta^2\) has always-even multiplicities (\(\lambda_j^2\)
  doubly degenerate). Both fixed checks pass standalone (11/11 F, 12/12
  D). The recorded run is (4): final bytes sha1
  `ef627cb8267c1b54b25206f17dea6938dc0bdf3d`, output
  `verify234_r1_output_v4.txt` - completed 04:51: `ALL CHECKS PASS`, 59
  `[PASS]`, zero FAIL, exit 0. Re-running the current script bytes must
  reproduce this; the v2 F FAILs and the v3 D FAIL are recorded check-code
  bugs and must not be read as mathematical failures. Expect B1 to
  dominate (~100 min); the addendum, `b1frac` and the standalone check
  runners are fast.
- **Positive controls are teeth:** the subclass controls (\(R=0\),
  \(\Delta=0\), \(EE^T=\mathbb I\)) must pass for the generic checks to be
  meaningful; a run without them is not a verification of this package.
