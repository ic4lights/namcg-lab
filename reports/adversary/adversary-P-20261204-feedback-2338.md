ADVERSARY: P (+C,B) | FINDINGS: 7 (hazard 2 / collision 3 / no-go 1 / claim-error 1) | PROBES: 5 | LIT: 3 verified / 0 unverified

Subject of attack: the 2026-12-04 external feedback proposal (verbatim in dispatch) that redefines the
microscopic matrix condensate "by construction, an algebra of operators already acting on the Hilbert space of
the emergent causal diamonds (or a direct subsystem thereof)", makes the matrix-to-modular map "an identification
rather than a derivation that must be discovered", asserts "everything else can stay" and "only the microscopic
ontology is altered so that the ledger can actually be closed".

## Source reading

Digest: `scripts/make_digest.py --check` = DIGEST CURRENT at run start; `dirty-chapters: no` (scratch/digest.md:8).
Read in full: chapters/appH-microscopic-proofs.tex L1-175 (Problem A ledger + all conditional paragraphs,
Problem B ledger L756-777, Problem D ledger L1563-1586, Problem E ledger L2607-2618, Problem F ledger
L2860-2881); chapters/ch17-agenda.tex L1-130 (labels/criterion + Problem B), L325-369 (Problem D), L370-414
(Problems A, E, F), L688-757 (sec:ch17-done); chapters/ch03-matrix-action.tex L85-137 (ass:aux-metric,
def:matrix-coords), L330-371 (ass:dictionary incl. the quadratic-transfer no-go passage);
chapters/ch04-vierbein-emergence.tex L300-333 (ass:lorentzian); chapters/ch16-falsifiers.tex L139-183.
Status: digest + targeted reads (no full scan; not required for this mode).

Verified literature (Crossref records fetched this session):
- Bisognano & Wichmann, "On the duality condition for quantum fields", J. Math. Phys. 17 (1976) 303-321,
  DOI 10.1063/1.522898. Matches bib/namcg.bib:267-273.
- Hislop & Longo, "Modular structure of the local algebras associated with the free massless scalar field
  theory", Commun. Math. Phys. 84 (1982) 71-85, DOI 10.1007/bf01208372. Matches bib/namcg.bib:276-282.
- Gomis & Mehen, "Space-time noncommutative field theories and unitarity", Nucl. Phys. B 591 (2000) 265-276,
  DOI 10.1016/s0550-3213(00)00525-3. Matches bib/namcg.bib:1271-1277.

## Findings

### F1  PLAN-HAZARD — blocking — the criterion text already forecloses the proposal's closure claim

Quote: "Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived
without invoking it. **Renaming the same map does not meet this item.**" (chapters/ch17-agenda.tex:704-706).
Supporting: "Keeping an assumption, treating a quantity as an input, narrowing the scope, or choosing a scope
that leaves a branch unresolved ... does not close the problem ... A critical-path problem is met for the
matrix-derived label only by a derivation from the matrix theory; an external justification, model input,
imposed premise, or reduced scope supports at most a scope-limited Presentation-B model."
(chapters/ch17-agenda.tex:64-75); "Any critical-path item met only by an imposed premise, input, or reduced
scope likewise yields at most a scope-limited model or programme, never the matrix-derived label."
(chapters/ch17-agenda.tex:742-745). The option the feedback proposes is already priced in the ledger: a
"scope-limited Presentation-B model may retain Assumption~\ref{ass:dictionary} and claims no derivation from
the matrix model" (chapters/appH-microscopic-proofs.tex:17-20; chapters/ch17-agenda.tex:378-382), and the
Presentation-B label "is not matrix-derived, does not close critical-path problems, and does not satisfy the
criterion of Section~\ref{sec:ch17-done}" (chapters/ch17-agenda.tex:101-103).
Break argument: the proposal changes which primitive the map is stated in, not the map's content — it is exactly
the renaming/ imposed-premise route the criterion excludes. "So that the ledger can actually be closed" is false
as stated: the ledger outcome of this route is the already-recorded PROGRAMME CONDITIONAL / Presentation-B
disposition, not closure; the matrix-derived label becomes unreachable-by-construction (an ontology that builds
the target into the primitive forfeits derivation by definition). This is a scope change wearing an ontology.
Smallest test: apply ch17:706 as the decision rule to the proposal's Problem-A paragraph. What would defeat the
hazard: an explicit re-derivation of B, D1, F, G-derived and N from the new primitive WITHOUT invoking
ass:dictionary on any chain — the feedback supplies none.

### F2  PLAN-HAZARD — major — the primitive presupposes the causal structure whose emergence is the target

The proposal's primitive is "an algebra of operators already acting on the Hilbert space of the emergent causal
diamonds (or a direct subsystem thereof)". A causal diamond is a region of the emergent Lorentzian geometry
(defined only after the composite metric of Chapter 4; signature itself an open target: Problem E,
chapters/ch17-agenda.tex:394-399; Assumption~ass:lorentzian, chapters/ch04-vierbein-emergence.tex:316-328).
The manuscript's own modular inputs run the opposite direction and are region-first theorems: Bisognano-Wichmann
"identifies the vacuum modular Hamiltonian with 2\pi times the boost generator that fixes the wedge", and for
diamonds the identification "is established for the free massless scalar field ... through conformal covariance"
(chapters/appH-microscopic-proofs.tex:31-38) — in both, the wedge/double-cone region of a background geometry is
an INPUT of the theorem (verified records above). The book already bans the imported-metric move for Problem B:
"Derive \(\delta S_D=0\) ... without importing Jacobson's hypothesis from a theory that already has a metric"
(chapters/ch17-agenda.tex:128-129). And the direction of derivation the proposal reverses is stated as the
requirement: "A complete derivation from~\eqref{eq:Smatrix} to~\eqref{eq:Smicro} would construct, from the
spectra of \(\hat X^\mu\), a commutative manifold, a Weyl map, and a slowly varying matrix-valued field ..."
(chapters/ch03-matrix-action.tex:337-341). "Or a direct subsystem thereof" is worse: a tensor-factor
decomposition of a local diamond algebra is itself geometric (split-type) structure.
Scope note: the hazard binds only against the proposal AS STATED. If a spacetime-independent construction of
"the Hilbert space of a diamond" were supplied, the presupposition charge would fall — the feedback supplies no
such construction, so as stated the kinematics is indexed by regions of the geometry it is to produce.
Smallest test: ask the proposer to write \(\mathcal{H}_{\diamond}\) and the algebra before the metric is
derived. If every definition needs the metric first, the proposal is the metric derived from itself.

### F3  ASSUMPTION-COLLISION — major — diamond-operator ontology vs ass:aux-metric and def:matrix-coords

Quote 1: "Whenever Presentation~B is in use, \(g^{(0)}_{\mu\nu}\) is a fixed scaffold, usually taken flat ...
It is not varied in the Einstein--Hilbert sense. Varying the \emph{emergent} metric \(g_{\mu\nu}\) ... is a
different operation." (chapters/ch03-matrix-action.tex:87-93).
Quote 2: "Let \(\mathcal{H}\) be a separable Hilbert space and let \(\hat X^\mu\) ... be Hermitian operators on
\(\mathcal{H}\). The fundamental kinematic relation of Presentation~A is \([\hat X^\mu,\hat X^\nu]=i\Theta^{\mu\nu}\)"
(chapters/ch03-matrix-action.tex:99-108) — a kinematics not indexed by any spacetime region.
Joint inconsistency at the level of the quotes: the proposal's fundamental \(\mathcal{H}\) is the Hilbert space
OF AN EMERGENT region; the kinematic scaffold then carries emergent geometry, which is what ass:aux-metric
forbids the scaffold to do, while def:matrix-coords' Presentation A is spacetime-free. "Everything else can
stay" fails: the feedback does not preserve the two definitions it inherits; it silently moves the emergent
metric into the auxiliary scaffold side, or re-labels Presentation A as what the D passage calls "a theory of a
condensate field on an auxiliary spacetime".

### F4  ASSUMPTION-COLLISION — major — "everything else can stay" vs Problem D and the transfer sign no-go

Quote 1: "Either derive a local Lorentz gauge symmetry from the matrix algebra and condensate (D1), or state
that NAMCG is a theory of a condensate field on an auxiliary spacetime and stop calling Presentation~A
ontologically prior (D2) ... Under D2, even with these operators specified, the result is only a scope-limited
Presentation-B model: D remains OPEN and CRITICAL PATH, and a full matrix-derived spectrum is not established."
(chapters/ch17-agenda.tex:333-345; ledger mirrors it, chapters/appH-microscopic-proofs.tex:1567-1570).
Quote 2: "Within the quadratic transfer class the requirement sharpens to a no-go ... the sign of the kinetic
term is an independent datum of the dictionary rather than an open consequence of the transfer"
(chapters/ch03-matrix-action.tex:362-363; matching clause "this is a matching condition, not an established
result", ch03:360-361).
Break argument: re-ontologizing the DOF as operators on a region's Hilbert space is structurally "stop calling
Presentation A ontologically prior" — the manuscript's own recorded consequence is D2-scope, D stays OPEN.
Separately, the recorded no-go lives INSIDE the dictionary content (sign/Newton matching), so making the map an
"identification" relocates but does not discharge it: F's "G_eff is not an input" (chapters/ch17-agenda.tex:723-725)
is untouched by renaming, and the ledger records F OPEN/PROGRAMME CONDITIONAL on exactly that (appH:2864-2867).

### F5  ASSUMPTION-COLLISION — minor — falsifier grip on the microscopic theory

Quote: "A cutoff that cannot serve Newton and Lorentz together. If the only way to obtain \(\Geff=G_{\mathrm{N}}\)
forces \(\LUV\) into a regime where Lorentz-violating \(\Theta^{\mu\nu}\) corrections are already excluded by
current bounds, the coefficient map and the kinematic algebra cannot coexist."
(chapters/ch16-falsifiers.tex:172-176). The killer tests the \(\Theta^{\mu\nu}\) of the kinematic algebra
(eq:NC) against the coefficient map. Under the proposal \(\Theta\) becomes a bookkeeping label of a chosen
operator basis of the diamond algebra, with no stated link from the new ontology to the same observable
Lorentz-violating content; the proposal's "everything else stays" leaves this killer floating on Presentation B
only. Minor because the Presentation-B content, if kept verbatim, still carries the falsifier — but then F1
applies unchanged. Falsifiability does not improve under the proposal; it survives only on the unchanged
Presentation-B half.

### F6  NO-GO-APPLIES — the recorded scalarity dichotomy binds the proposal's finite-N regularization

The proposal's "identification" of matrix indices with a preferred operator basis is exactly the datum the
manuscript's recorded dichotomy covers: "This datum is independent of the state if and only if every commutator
\([\hat X^I,\hat X^J]\) is scalar; in finite dimension the trace forces such a scalar to vanish, so ... every
finite-\(N\) matrix regularization with noncommuting coordinates realizes the complement: the commutator is
traceless, hence non-scalar, and the state-induced bivector has nontrivial spread over states"
(chapters/appH-microscopic-proofs.tex:144); and rank 4 "needs an infinite-dimensional Hilbert space"
(chapters/appH-microscopic-proofs.tex:162). These are bounded statements inside their stated hypothesis classes
(finite dimension; Lie-type class; constant-\(\Theta\) Abelian class, appH:130-136). Inside those classes the
proposal's promises fail as a matter of recorded fact: no state-independent bivector, no state-selected leaf,
no finite-dimensional dictionary tensor. Beyond them lies the Moyal/class regime, which the same ledger block
records as not selected by any matrix-side object: "Within the constant-\(\Theta\) Abelian class the Weyl symbol
map ... carry no semiclassical-chart datum ... no matrix-side object -- symbol map, ordering convention, trace
pairing, state, or condensate -- resolves the semiclassical-chart selection"
(chapters/appH-microscopic-proofs.tex:142). The no-go is not fatal beyond its quotes: chart-resolving data from
outside the class (noncentral condensate backgrounds, Presentation-B vacuum correspondence) are explicitly kept
open (appH:142) — the point is that the proposal supplies no such datum.

### F7  CLAIM-ERROR-CANDIDATE — minor — "an identification rather than a derivation that must be discovered"

The proposal's own key phrase. Even granting the new ontology, the map content still requires "the Hilbert
space, Weyl map, continuum limit, and error at each order in \(\Theta\)"
(chapters/ch17-agenda.tex:390-392) and a sign/matching datum (ch03:358-363); those do not become discovered
facts by fiat — they remain the unresolved choices the proposal inherits. Candidate error in the proposal's
claim, not in the manuscript; routed for the feedback's author, severity minor.

## Counterexample / toy (F6 evidence, check not proof)

`scratch/adversary/adv_fb20261204_identification_toy.py` (output
`scratch/adversary/adv_fb20261204_identification_toy.out`): the identification made BY CONSTRUCTION
(\(\mathcal{A}=M_N\), fixed \(\mathcal{H}=\mathbb{C}^N\), state \(\rho_0\), preferred eigenbasis of
\(\rho_0=-\ln H_D\)) and the feedback's promises fail inside the toy:
- C1: \([X,Y]=i\Theta I\) with \(\Theta\neq0\) impossible at finite \(N\) (numerically \(|\mathrm{tr}[X,Y]|/N
  \sim10^{-16}\); residual distance to any \(cI\) bounded away from 0). The sympy step reduces
  \(\mathrm{tr}[X,Y]\) to \(\mathrm{tr}(XY)-\mathrm{tr}(YX)\) (cyclic, not syntactically 0) — the numeric
  bound carries that check; honest labeling.
- C1b: integrable ("flat translation") derivations force the central component to 0 — a nondegenerate constant
  \(\Theta\) requires a non-integrable frame, i.e. NOT the constant-coefficient dictionary called tautological.
- C2: the state-induced bivector spreads strongly over pure states (max spread 20.4 vs mean norm 0.25; Pfaffian
  range 0.001-41.6): the algebra alone selects no leaf bivector — the recorded chart-blindness/selection gap
  (appH:138-144) reappears verbatim on the diamond side.
- C3: degenerate \(H_D\) spectra leave a \(U(2)\times U(2)\) unitary freedom relabelling the "preferred basis"
  with identical primitive data \((\mathcal{A},\rho_0)\) — "matrix indices label a preferred basis" adds no
  selection datum; selection is exactly the Weyl-map/chart content of ch17:390-392.
- C4: the canonical Hilbert-Schmidt Gram of four frame elements is positive definite for every sampled state
  (min eigenvalue \(>0\) over 200 trials; structurally \(\mathrm{tr}(h^2)\ge0\)): "the vev directly supplies
  the vierbein" supplies a Euclidean-signature metric; \((-,+,+,+)\) must be inserted by hand — precisely
  ass:lorentzian, "borrows its signature from \(\eta_{AB}\). Nothing in the potential selected \((-,+,+,+)\)"
  (chapters/ch04-vierbein-emergence.tex:316-319).
Caveat kept in scope: finite-dimensional checks do not exclude the infinite-dimensional (Moyal/class) escape;
that regime is already governed by appH:90-162 including "they do not select this class from the matrix
condensate" (appH:130-131).

## Survived

- survived: the free/Poisson-sector conditional lemma of Problem A (appH:22-58) — the proposal neither violates
  nor extends it; probes: anchor re-read, no re-derivation needed (its hypotheses: constant \(\Theta\),
  quadratic sector, massless-scalar part, BW/HL theorems as cited).
- survived: manuscript's own scalarity-dichotomy and finite-N trace claims (appH:144,162) — my C1/C2 probes
  independently reproduced them numerically rather than breaking them.
- survived: ass:dictionary's recorded no-go passage within its stated quadratic transfer class (ch03:362) —
  probed for an escape by re-identification; none available within the class.

## Scripts

- `scratch/adversary/adv_fb20261204_identification_toy.py` — re-run:
  `python -I scratch/adversary/adv_fb20261204_identification_toy.py`; covers C1, C1b, C2, C3, C4 above
  (numpy + sympy, runtime seconds). Output pinned at
  `scratch/adversary/adv_fb20261204_identification_toy.out`.

## What this is not

Warnings routed to the author/pipeline, not verdicts: nothing here changes any status label, priority or
completion classification, and no finding stops a run or closes/narrows any problem. No fix or replacement
route is proposed. F1-F5 bind against the proposal AS STATED and quote the exact hypothesis classes they bind
within; the bounded no-gos (F6) close nothing beyond their quoted classes, and the toy (C1-C4) is a check, not
a proof, and does not exclude escapes outside the classes quoted from appH. Emergence of spacetime is not
attacked or traded: no hazard here is offered a non-emergent resolution.
