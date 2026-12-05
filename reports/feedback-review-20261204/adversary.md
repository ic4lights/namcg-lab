# Adversary memo — external feedback of 2026-12-04 (matrix-to-modular "identification")

Author: adversary (advisory). Findings are warnings routed to the author/pipeline; no status label is changed
and nothing here is a verdict. Full version with verified literature records and probe output:
`reports/adversary/adversary-P-20261204-feedback-2338.md`; probes:
`scratch/adversary/adv_fb20261204_identification_toy.py` (+ `.out`). Read: digest + targeted reads; digest
CURRENT at dispatch, `dirty-chapters: no`.

## F1. PLAN-HAZARD — blocking — renaming cannot close A; the criterion text forecloses it

- The feedback's thesis: make the condensate "by construction, an algebra of operators already acting on the
  Hilbert space of the emergent causal diamonds", so the map becomes "an identification rather than a derivation
  that must be discovered" and "the ledger can actually be closed".
- `chapters/ch17-agenda.tex:704-706`: "Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of
  the other items are re-derived without invoking it. **Renaming the same map does not meet this item.**"
- `chapters/ch17-agenda.tex:64-75` ("Keeping an assumption ... or reduced scope supports at most a
  scope-limited Presentation-B model") and `:742-745` ("Any critical-path item met only by an imposed premise,
  input, or reduced scope likewise yields at most a scope-limited model or programme, never the matrix-derived
  label").
- The route is already priced in: `chapters/appH-microscopic-proofs.tex:17-20` — a scope-limited Presentation-B
  model "may retain Assumption~\ref{ass:dictionary} and claims no derivation from the matrix model", A stays
  OPEN/PROGRAMME CONDITIONAL (`appH-microscopic-proofs.tex:16`); the Presentation-B label "does not close
  critical-path problems" (`ch17-agenda.tex:101-103`).
- Break: the proposal changes the primitive naming the same map, and forfeits the matrix-derived label by
  construction (an ontology that builds the target map into the primitive cannot also derive it). This is a
  scope change in ontology clothing.
- What would defeat it: an explicit chain re-deriving B, D1, F, G-derived, N from the new primitive without
  ass:dictionary on any chain. The feedback offers none.

## F2. PLAN-HAZARD — major — the new primitive presupposes the geometry it is to produce

- Primitive = algebra of operators on "the Hilbert space of the emergent causal diamonds (or a direct subsystem
  thereof)"; a causal diamond is a region of the emergent Lorentzian metric, whose signature is itself an open
  critical-path target (`ch17-agenda.tex:394-399`; `ch04-vierbein-emergence.tex:316-328` ass:lorentzian).
- The modular facts used in the book run region→modular, with the region as theorem input:
  `appH-microscopic-proofs.tex:31-38` (Bisognano-Wichmann wedge boost; Hislop-Longo double cones via conformal
  covariance). Verified records: Bisognano-Wichmann, J. Math. Phys. 17 (1976) 303, DOI 10.1063/1.522898;
  Hislop-Longo, Commun. Math. Phys. 84 (1982) 71, DOI 10.1007/bf01208372.
- The book already bans the imported-metric move for B: "without importing Jacobson's hypothesis from a theory
  that already has a metric" (`ch17-agenda.tex:128-129`), and states the required direction of derivation:
  manifold, Weyl map, field "from the spectra of \(\hat X^\mu\)" (`ch03-matrix-action.tex:337-341`).
- Scope: binds against the proposal as stated; "or a direct subsystem thereof" additionally needs
  geometry-dependent split/factorization structure.
- What would defeat it: a spacetime-independent construction of \(\mathcal{H}_{\diamond}\) and its algebra,
  written before the metric is derived. None is supplied.

## F3. ASSUMPTION-COLLISION — major — vs ass:aux-metric and def:matrix-coords ("everything else can stay" fails)

- `ch03-matrix-action.tex:87-93`: the auxiliary scaffold "is not varied in the Einstein--Hilbert sense. Varying
  the \emph{emergent} metric ... is a different operation." `ch03-matrix-action.tex:99-108`: Presentation A's
  Hilbert space carries no region data.
- Jointly inconsistent with the proposal: its fundamental \(\mathcal{H}\) is indexed by an EMERGENT region, so
  the kinematic scaffold carries emergent geometry — precisely the separation those passages maintain. Either
  definition (or the direction of `ch03-matrix-action.tex:337-341`) must go; "everything else can stay" is
  contradicted at the level of these quotes.

## F4. ASSUMPTION-COLLISION — major — vs Problem D (D2 alternative) and the dictionary sign no-go

- `ch17-agenda.tex:333-345`: "Either derive a local Lorentz gauge symmetry from the matrix algebra and
  condensate (D1), or state that NAMCG is a theory of a condensate field on an auxiliary spacetime and stop
  calling Presentation~A ontologically prior (D2) ... Under D2 ... D remains OPEN and CRITICAL PATH"; ledger
  mirror `appH-microscopic-proofs.tex:1567-1570`.
- `ch03-matrix-action.tex:358-363`: the dictionary's kinetic-term sign is "an independent datum ... rather than
  an open consequence of the transfer" (recorded no-go inside the stated quadratic transfer class); F requires
  that \(G_{\mathrm{eff}}\) "is not an input" (`ch17-agenda.tex:723-725`; ledger
  `appH-microscopic-proofs.tex:2864-2867`).
- Break: re-ontologizing DOF as operators on region Hilbert spaces is the D2-direction move (D stays OPEN); and
  the identity-by-construction relocates but does not discharge the sign/Newton matching.
- What would defeat it: a demonstration that the new primitive supplies the kinetic sign and the local-Lorentz
  gauge content without new imposed premises.

## F5. ASSUMPTION-COLLISION — minor — falsifier grip

- `ch16-falsifiers.tex:172-176` tests the kinematic algebra's \(\Theta^{\mu\nu}\) against the coefficient map.
  Under the proposal \(\Theta\) becomes basis bookkeeping with no stated link to the same Lorentz-violating
  observables; the killer then rests on the Presentation-B half alone. Falsifiability is not strengthened; it
  survives only where the proposal changes nothing. Defeater: a derivation from the new ontology of the same
  observable \(\Theta\)-corrections.

## F6. NO-GO-APPLIES — recorded scalarity dichotomy binds the finite-N "identification"

- `appH-microscopic-proofs.tex:144`: state-independent bivector iff commutators scalar; "in finite dimension
  the trace forces such a scalar to vanish, so ... every finite-\(N\) matrix regularization ... realizes the
  complement"; `:162`: rank 4 "needs an infinite-dimensional Hilbert space"; `:130-136,142`: the
  constant-\(\Theta\) class "do[es] not select this class from the matrix condensate" and "no matrix-side object
  ... resolves the semiclassical-chart selection".
- Toy counterexample to the feedback's promises, identification made by construction (\(\mathcal{A}=M_N\),
  fixed \(\mathcal{H}\), state \(\rho_0\), preferred eigenbasis): dictionary tensor \([X_\mu,X_\nu]=i\Theta_{\mu\nu}I
  \neq 0\) impossible (trace); integrable frames force \(\Theta=0\); state-induced bivector spreads over states
  (no selected leaf); degenerate \(H_D\) leaves \(U(2)\times U(2)\) basis freedom (no selected preferred basis);
  canonical Hilbert-Schmidt Gram positive definite (signature must be inserted: `ch04-vierbein-emergence.tex:316-319`).
  Check, not proof; finite-dimensional only; the Moyal escape is already governed by the quoted appH block.
- Bounded: none of this closes the proposal's route beyond the quoted classes; chart-resolving data outside the
  class remain explicitly open (`appH-microscopic-proofs.tex:142`).

## F7. CLAIM-ERROR-CANDIDATE — minor — "identification rather than a derivation that must be discovered"

- Even granted the ontology, the map still requires "the Hilbert space, Weyl map, continuum limit, and error at
  each order in \(\Theta\)" (`ch17-agenda.tex:390-392`) plus the sign/matching datum
  (`ch03-matrix-action.tex:358-363`). Those choices do not become discovered by fiat. Error is in the proposal's
  claim, not in manuscript text.

## Net read

The proposal does not close Problem A: by the criterion's own words (F1) it is the excluded renaming/imposed-
premise route, at best re-scoping A to the already-recorded Presentation-B disposition while costing D and the
matrix-derived label (F4). Its primitive presupposes the emergent causal structure (F2) and collides with the
scaffold/kinematics separation the book maintains (F3). Inside the hypothesis classes the book itself records,
each promised tautology fails (F6). It is, as far as the ledger is concerned, a scope change; per
`ch17-agenda.tex:742-745` it can yield at most a scope-limited model, never closure. No label changed; the
feedback's author and the next gatekeeper dispatch are the routed recipients.
