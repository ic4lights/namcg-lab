# Advisory memo: external feedback on the matrix-to-modular interface (fundamentality review)

Date: 2026-12-04. Round: ADVISORY REVIEW (no proposal filed; no manuscript, ledger, or status change; no
build/digest scripts run). Digest basis: `scratch/digest.md` read this round, head `39a4cb38b4723b963a70aec5f5bf9fb565a0760c`,
chapters-hash `cbe42e16b09ed754`, 30 files, `dirty-chapters: no`, no duplicate labels.
Path note: the dispatch specified `reports/feedback-review-20261204/fundamentality.md`; the fundamentality
role may write only under `proposals/` (guard-enforced), so the memo is filed here for the orchestrator to
copy to the intended location.

The feedback is treated as an UNVERIFIED CLAIM under evaluation, not an instruction.

## 1. What the feedback claims, precisely

Verbatim:

> "Redefine the microscopic matrix condensate so that it is, by construction, an algebra of operators already
> acting on the Hilbert space of the emergent causal diamonds (or a direct subsystem thereof). In other words,
> make the matrix-to-modular map an identification rather than a derivation that must be discovered."

> "Let fundamental DOs be operators in the local von Neumann algebras of the causal diamonds themselves, with
> the 'matrix' indices labelling a preferred basis or representation in which the modular Hamiltonian takes a
> simple form. The condensate expectation value then directly supplies the vierbein, the entanglement
> equilibrium condition is a statement about the state on those algebras, and the commutator dictionary becomes
> tautological. This sacrifices the pure 'no metric, no modular structure presupposed' claim. The remaining
> problems (coefficients, ghosts, signature, etc.) then become ordinary calculations inside a system whose
> infrared geometry is already modular by design. The self-auditing ledger stays; only the microscopic ontology
> is altered so that the ledger can actually be closed."

Decomposed into four testable claims:

- **K1 (diagnosis):** the programme is "blocked at the matrix-to-modular interface (Problem A and its
  dependents)".
- **K2 (core change):** redefine the microscopic condensate to *be*, by construction, an operator algebra on
  the Hilbert space of the (emergent) causal diamonds or a direct subsystem thereof; the matrix-to-modular map
  becomes an identification, not a derivation.
- **K3 (mechanism):** fundamental DOs live in the diamonds' local von Neumann algebras; "matrix" indices label
  a preferred basis in which the modular Hamiltonian is simple; the condensate VEV "directly supplies the
  vierbein"; entanglement equilibrium becomes a statement about a state on those algebras; the commutator
  dictionary "becomes tautological".
- **K4 (cost/benefit):** the cost is the "no metric, no modular structure presupposed" claim; the benefit is
  that coefficients, ghosts, signature "become ordinary calculations" and "the ledger can actually be closed".

K1 is checked in §2(b)-first-paragraph; K2/K3 in §2(b)-(c); K4 in §2(d). One preliminary: the quoted claim
said to be sacrificed, "no metric, no modular structure presupposed", **does not occur verbatim anywhere in
`chapters/`** (grep for `presuppos`). The live passages that carry that content are
`ch03-matrix-action.tex:66-71` ("There is, at the outset, no manifold. The dynamical objects are Hermitian
operators \(\hat X^\mu\) acting on a Hilbert space \(\mathcal{H}\).", ch03:67), `ch03:81-85` ("This book
treats Presentation~A as the ontological starting point and Presentation~B as the background-field language",
ch03:81), and the closure clauses `appH-microscopic-proofs.tex:752` ("before the composite metric is defined")
and `appH:786` ("without presupposing that metric"), `ch17-agenda.tex:136-137` ("no use of an
already-existing metric"). The evaluation below is against those live passages, which are stricter and more
precise than the feedback's paraphrase.

## 2. Findings

### (a) The exact core aspects the feedback would change (register)

Derived from the current manuscript (digest + full reads of every passage cited; list of full reads in §5).

| # | Core aspect (label) | Locus | What it states | Dependents |
|---|---|---|---|---|
| 1 | Presentation A ontology | ch03:66-71 (quote at 67) | no manifold at the outset; dynamical objects are Hermitian \(\hat X^\mu\) on \(\mathcal H\) | ch03:81-85 ("ontological starting point"); Problem D1 (ch17:715-720); the whole "matrix-derived" chain |
| 2 | def:matrix-coords, eq:NC | ch03:99-115 | \([\hat X,\hat X]=i\Theta\), c-number default | eq:Smatrix; ass:dictionary; Problem A record (appH §"Problem A", appH:12-755) |
| 3 | eq:Smatrix (dynamics) | ch03:142-157 | the matrix action; the only microscopic dynamics | Problems C, D, F, N all quantify over it (e.g. appH:1610, appH:4759, ch2605-2606 note) |
| 4 | eq:VEV + frame choice; ass:frame-lock; ass:nondeg | ch03:251-271; ch04:170-175 | VEV \(=v\mathbb I\) in a basis "chosen that identifies internal and tangent directions"; locked frame assumed | D's missing step demands these be *derived* (appH:1599-1600); ch17:718-720 |
| 5 | ass:dictionary (the bridge) | ch03:345-364; restated ch17:383-392 | \([\hat X_\mu,\Phi]\leftrightarrow i\Theta_{\mu\nu}D^\nu\Phi+\dots\); "not an established result" (ch03:360-364); "the most important unproved bridge" (ch03:366) | ch08 heat kernel "contingent on the dictionary" (ch03:366-370); B, F DERIVED-status clause ch17:674-676; criterion item 1 ch17:704-706 |
| 6 | def:vierbein (Repair I); def:composite-metric | ch04:116-137 ("It is not a vierbein", 131); ch04:155-166 eq:g-from-e | \(e^A_\mu=\langle\Phi\rangle\)-derived placeholder, explicitly *not* a vierbein; "closer to a magnetization" (ch04:205) | ch05 decomposition; ch17 B/C/F chains; signature discussion ch04:316-333 |
| 7 | Diamonds and their algebras | ch02:388-401 eq:diamond (\(D(p,q)=J^+(p)\cap J^-(q)\), 396); ch06:87-95 ("From here on the causal structure is that of the \emph{emergent} metric", 91) | a diamond is defined from the causal structure of the **emergent** metric | ass:EE (ch06:70-83); A_D (ch06:125-131, Presentation-A version "after the dictionary", 129); def:rhoD (ch06:132-147); eq:HD-boost (ch06:154-173); Problem B |
| 8 | Claim 2 (entanglement equilibrium) | ch06:32-56 ("Claim~2 is the load-bearing physical hypothesis of NAMCG", 53) | the condensate state is entanglement-stationary on diamonds of its *emergent* metric; "does not pretend that Claim 2 has been derived from the path integral of Chapter 3" | ass:EE; Problem B; ch12 HBEV chain |
| 9 | Problem A closure clause | appH:747-754 (quote at 752) | the missing step is an error-controlled identification of the algebraic inclusion generated by \(K_0\) (or \([\hat X,\Phi]\)) with \(H_D\) or \(U_{\rm ent}\), for the general matrix model **before the composite metric is defined** | ch17:377-392; criterion item 1 |
| 10 | Problem B closure clause | appH:782-791 (quote at 786); ch17:130-137 | derive \(\delta S_D=0\) "without presupposing that metric", with "a specified map \(g^{(0)}\mapsto g\)", "and no use of an already-existing metric" | criterion item 2 (ch17:707-710) |
| 11 | Completion criterion | ch17:693-757 | DERIVED = no remaining assumed premise (700-701); "Renaming the same map does not meet this item" (706); imposed premise/input/reduced scope "yields at most a scope-limited model ... never the matrix-derived label" (742-745); "The attempt is written so that it can fail in public" (756-757) | every label |
| 12 | The D1/D2 fork (precedent) | ch17:329-370, esp. 336 ("stop calling Presentation~A ontologically prior"), 344, 737-745; appH:1593-1606 ("state that Presentation~A is not ontologically prior (the present text does the latter)", 1594-1596) | the manuscript has already adjudicated *a milder version* of the feedback's move: abandoning A's ontological priority yields at most a scope-limited Presentation-B model; D stays OPEN and CRITICAL PATH | K2/K3 are that concession generalized to the modular side |

Aspects the feedback does **not** mention but would render stale or false: appH:138-142 (chart-blindness
results), appH:220-268 (dictionary-free cut family, appH:227 "invokes no chart"), appB:110-115 ("In
Presentation~A the same construction requires Problem~A"), the entire Problem A research record appH:12-755,
and the Presentation-A/B framing of ch03:55-95 and ch17:93-109.

### (b) Does the identification dissolve the Problem A gap or relocate it? (K1, K3)

**On K1 (gating), re-derived from the current sources.** Partly true, narrower than stated. The current
dependency order (ch17:650-669) is D1 → C → F → N → B → G, and A is *not* upstream of D1 or C: "Problems~A
and~E are not placed in this sequence ... either may be attacked at any point. A derivation of B or F that
still invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is" (ch17:671-676). So A gates
B, F, G *for the matrix-derived label* (and hence N via F, appH:4750-4756, 4758-4765), but the first two
declared steps (D1, C) are Presentation-B-internal work that the feedback's change would neither enable nor
require. The programme is not "blocked" at A in the sense that nothing else can proceed; A gates the *label*
of several items.

**On K2/K3 (the substance): the identification relocates the gap and, where it appears to close it, destroys
the hypothesis instead.** Four independent observations, each from source text.

1. **The region-algebra assignment is the hard part, and it is presupposed, not supplied.** To say "the
   matrix algebra *is* the algebra \(\mathcal A_D\) of the diamond \(D\)" requires, for each region, a
   subalgebra. The manuscript states the only Presentation-A definition of \(\mathcal A_D\) available: "the
   operators generated by the spectral projections of \(\hat X^\mu\) whose eigenvalues lie in \(D\), **after
   the dictionary** of Assumption~\ref{ass:dictionary}" (ch06:125-131, quote at 129) — i.e. it is available
   only if the very map the feedback wants to abolish has been established. The feedback moves the unproved
   content from "the modular Hamiltonian of \(\mathcal A_D\) is the matrix \(K_0\)" (the appH:747-754 target)
   to "the assignment \(D\mapsto\mathcal A_D\) exists on the microscopic Hilbert space", which is strictly
   *more* content: it asserts the net of regions before the metric exists. Problem A's missing step is not
   dissolved; it is relocated one line earlier and enlarged. (Classification: established textual fact that
   ch06:129 defines \(\mathcal A_D\) only via the dictionary; the "strictly more content" claim is an
   established logical entailment of that text, not a computation.)
2. **The "preferred basis" is exactly the obstruction the ledger already proved chart-blind.** Within the
   constant-\(\Theta\) class, "no matrix-side object -- symbol map, ordering convention, trace pairing, state,
   or condensate -- resolves the semiclassical-chart selection" and "chart-resolving data must come from
   outside the class" (appH:138-142). A basis in which "the modular Hamiltonian takes a simple form" is a
   chart/frame selection. Positing it is the move ass:frame-lock already makes as an assumption
   (ch03:264-271), whose derivation Problem D explicitly demands (appH:1599-1600; ch17:718-720). Under the
   feedback's ontology the vierbein is no longer an emergence *target*: "the condensate expectation value then
   directly supplies the vierbein" is true by construction precisely because the frame was built into the
   choice of basis (compare ch03:285-289, Presentation B's vierbein is "the additional structure that
   Presentation~B puts in by hand so that a vierbein can exist"). Ch04's whole Repair-I honesty ("It is not a
   vierbein", ch04:131; "closer to a magnetization", ch04:205) is retained only if the question "why this
   frame?" stays open — the feedback answers it by stipulation. Rule 3: a problem "solved" by defining the
   sought structure into the ansatz is not solved; target D1 and the vierbein-emergence target stay OPEN.
3. **"Entanglement equilibrium is a statement about the state on those algebras" deletes the dynamics that
   Problem B asks about.** Problem B's target is to "derive \(\delta S_D=0\) ... without importing Jacobson's
   hypothesis from a theory that already has a metric", closure requiring fixed-volume tensor-block variations
   "from the microscopic action" and "no use of an already-existing metric" (ch17:130-137; appH:782-791). If
   the fundamental DOs are already operators on diamond algebras with a chosen modular Hamiltonian, there is
   no microscopic action left to derive stationarity from (eq:Smatrix, ch03:142-157, is gone; ch06:53-56's
   careful refusal to "pretend that Claim 2 has been derived from the path integral of Chapter 3" becomes
   moot). The condition \(\delta S_D=0\) would then reproduce Jacobson's *Claim 1* — a theorem that assumes a
   metric (ch06:32-56) — inside a framework that presupposes the same structure. Deriving nothing new because
   the theorem's hypothesis was reinstated is dissolution by hypothesis-destruction, not closure. Rule 3
   applies to B exactly as to D1.
4. **"Coefficients, ghosts, signature become ordinary calculations" is false as a description of F, N, E, and
   worse-than-current for E.** F's missing step is the gauge-fixed fluctuation/Goldstone/diffeomorphism-ghost/
   local-Lorentz-ghost operator list, per-sector proper-time limits, thresholds, continuation, counterterm
   scheme (appH:2873-2880); none of that is a matrix-to-modular datum — it is spectral data of a Hessian whose
   difficulty is untouched by where the algebras live. N's missing step is to derive from the matrix path
   integral that the graviton two-point function has no propagating Ostrogradsky ghost for \(p<\Lambda_{UV}\)
   at F's values (appH:4758-4765); under the feedback there is *no matrix path integral*, so N does not become
   ordinary — it loses its target (more dissolution). E's record shows signature is the opposite of ordinary:
   the regulated-integral analysis ends, repeatedly and conditionally, "It does not derive a signature ...
   and Assumption~\ref{ass:lorentzian} is not discharged. Problem~E remains open" (appH:2635-2637; further
   bounded obstructions at appH:2639-2644). Signature in the current core is borrowed from \(\eta_{AB}\)
   (ch04:316-319); the feedback borrows it twice — once in \(\eta_{AB}\), once in a causal-ordering of the
   diamonds it builds in at the foundation. The dictionary no-go the current text records (the quadratic
   transfer gives \(K^{\mu\nu}=\Theta^{\alpha\mu}g^{(0)}_{\alpha\beta}\Theta^{\beta\nu}\) nowhere proportional
   to \(g^{(0)}_{\mu\nu}\), and the kinetic sign is an independent dictionary datum, ch03:360-364) is not made
   easier by naming the map "identification": the obstruction was that no simple form exists in the class
   considered, and the feedback does not exhibit a model in which the modular Hamiltonian *does* take its
   "simple form" while a nontrivial Lorentzian vierbein still comes out of a VEV.
5. **Factorization objection (secondary).** "or a direct subsystem thereof" asks for a tensor-product-type
   subsystem structure of \(\mathcal H\) adapted to regions; appB:23-27 records that "Continuum quantum field
   theory does not have that tensor-product factorization. The algebraic definition (restriction to
   \(\mathcal A_D\)) is the honest one". The feedback's "direct subsystem" phrasing is, as written, weaker
   than the algebraic restriction the book already uses; at finite \(N\) the question is open but no
   construction is offered.

**Verdict (b): the gap is relocated (from Hamiltonian-identification to region-algebra assignment), and where
the feedback speaks of B (and N) the target is dissolved, not closed. No current target advances.** All items
in this subsection are text-anchored derivations/entailments, not computations; no new mathematics was needed
to see it, which is itself diagnostic: the feedback contains no computation that the current Problem A record
does not already formalize.

### (c) Circularity and emergence test

- **Diamonds need the metric they are built from.** \(D(p,q)=J^+(p)\cap J^-(q)\) is defined from the
  chronological causal structure (ch02:388-401, eq:diamond at 394-396), and ch06:87-95 states explicitly that
  "From here on the causal structure is that of the \emph{emergent} metric~\eqref{eq:g-from-e}, not of the
  auxiliary scaffold" (quote at 91). There is therefore no definition of "the causal diamonds themselves"
  independent of the composite metric in the current core.
- **Reading I — diamonds as INPUT.** If local algebras of fundamental diamonds (with their modular flows and
  their causal incidence structure) are taken as the microscopic ontology, then a Lorentzian-flavoured causal
  order is non-emergent: the causal structure of a Lorentzian geometry is spacetime structure, and taking it
  as fundamental makes spacetime — in the only sense that matters for the emergence question — fundamental,
  with the smooth metric a derived but presupposed-in-spirit avatar. The feedback concedes the point ("This
  sacrifices the pure ... claim"). Per the standing hard invariant of the fundamentality charter (spacetime
  stays emergent; author directive, standing), options that make spacetime or metric structure fundamental are
  excluded outright and are not even routed as STRUCTURAL options. Reading I is therefore **excluded, not
  recommended against**. (Classification: the exclusion is a rule application; the causal-structure-is-
  spacetime-structure step is an established conceptual fact about Alexandrov sets, text-anchored at
  ch02:388-401.)
- **Reading II — diamonds as OUTPUT.** The alternative reading — "the algebras are those that *turn out* to
  carry half-sided modular inclusions selected from matrix data, i.e. the diamonds are the fixed-point output
  of the microscopic dynamics" — is emergence-compatible. But then the "identification" is not a redefinition;
  it is a **theorem to be proved**, and it is precisely the statement the ledger records as not derived: "Nor
  is the statement that, in the diamond case, the positive spectral subspace generates a half-sided inclusion
  whose modular operator is \(H_D\)" (appH:47-48); "(a step not derived here, ...)" (appH:63). The feedback
  contributes no derivation toward it. What it *does* match, legitimately, is the direction of the existing
  dictionary-free cut program: projections \(P_\psi=1_{H_\psi}(X_2,X_3)\) in the von Neumann algebra generated
  by \(X_2,X_3\), where "its definition invokes no chart: no coordinate, metric or region of the emergent
  spacetime enters it" (appH:220-268, quote at 227) — with the ledger's own honesty that this "does not
  identify \(P_\psi\) with an emergent region". So Reading II is not a new route: it is the existing Problem A
  route, restated in operator-algebraic vocabulary. A grep of all `chapters/**/*.tex` for
  `half-sided|type III|Borchers|Longo|net of|Reeh|Schlieder|split property` finds the apparatus named only at
  appH:48, 63 (as not derived) and a Longo-2022 reference in the F record (appH:4382): the book does not
  currently *have* the net-of-algebras machinery the feedback's ontology would run on. (Grep-anchored claim;
  not a full-scan assertion, see §5.)
- **Is the goal preserved, weakened, or lost?** Reading I: lost — and measurably so under the manuscript's own
  rules: the new ontology is an imposed premise, so "Any critical-path item met only by an imposed premise,
  input, or reduced scope likewise yields at most a scope-limited model or programme, never the matrix-derived
  label" (ch17:742-745); worse, it is the renaming case the criterion names in advance: "Renaming the same map
  does not meet this item" (ch17:704-706). It is also the D2 move generalized, and the D2 fork is already
  adjudicated: "stop calling Presentation~A ontologically prior ... D remains OPEN and CRITICAL PATH"
  (ch17:336, 344; appH:1567-1570, 1594-1596). Reading II: preserved, because identical to the status quo.

### (d) What is given up, exactly; what is gained

Given up under Reading I (each item text-anchored):

1. Presentation A's founding premise and the ontological-priority statement (ch03:66-71, 81-85) — i.e. the
   referent of "matrix-derived" ceases to exist; the label becomes unreachable *in principle*, since no chain
   from the matrix theory exists by construction (ch17:696-701, 742-745).
2. Problem A's own closure clause: the identification must hold "before the composite metric is defined"
   (appH:752); the new ontology defines the metric's causal structure at the foundation, which is the direct
   negation of the clause.
3. Problem B's closure clauses "without presupposing that metric" (appH:786) and "no use of an
   already-existing metric" (ch17:136-137).
4. The derivational content of ch04: the vierbein-supplying VEV becomes the frame stipulation already
   recorded as Presentation B's hand-out (ch03:285-289; ch04:131, 205), contradicting D1's requirement that
   the locked frame be derived (appH:1599-1600).
5. Falsifiability-as-derivation: "The attempt is written so that it can fail in public. That is the point of
   Chapter~16" (ch17:756-757). Under Reading I the geometry-derivation claim is withdrawn, so the programme
   can no longer fail on it; the heat-kernel apparatus (ch08, ch03:366-370) would compute within a framework
   whose infrared output is guaranteed by the presupposed modular structure and would reproduce Claim 1
   (theorem with metric hypothesis, ch06:32-56). A guarantee of success is the loss of the test.
6. The live research record: the whole Problem A ledger (appH:12-755, including the chart-blindness results
   appH:138-142 and the dictionary-free cuts appH:220-268) would go stale, as would appB:110-115, the
   Presentation-A/B passages of ch03:55-95, ch06:87-147, ch17's Problem A/B/D entries, the dependency
   ordering (ch17:647-691) and criterion (ch17:693-757).
7. The tell: "The self-auditing ledger stays; only the microscopic ontology is altered **so that the ledger
   can actually be closed**." A ledger whose closure is engineered by no longer asking its open questions is
   not self-auditing; this sentence is, by rule 3, a request for closure by scope. The ledger's function in
   this book is to record what is *not* done ("What this appendix does not do", appH:5079-5086; appB:182-189
   "What this appendix will not do"); an ontology chosen to empty those entries defeats the function it is
   offered to preserve.

Gained under Reading I: nothing that bears on any current target — every apparent gain in §2(b) resolved to
relocation or dissolution. One harvestable element (Reading II): the feedback's *vocabulary* usefully states
Problem A's target lemma as a construction task — build a chart-free net \(\mathcal A(\cdot)\) of matrix
subalgebras (extending the \(P_\psi\) cuts of appH:220-268 beyond rank-two cuts) and derive that the
condensate state induces half-sided modular inclusions with modular Hamiltonian \(H_D\), before
eq:g-from-e is defined (appH:47-48, 747-754). That is a legitimate restatement of the existing critical-path
target, not a new ontology.

### Classification of the claims in this memo

- Textual quotations and their loci: established (read in full; file:line given).
- "K1 true only partially / A gates B, F, G for the label but not D1, C": established entailment of
  ch17:650-676 and appH:4750-4756.
- "Identification relocates rather than dissolves the gap": established relative to the manuscript's own
  definitions (ch06:129; appH:747-754) — a derivation from source text, not a new computation.
- "Reading I makes spacetime structure fundamental": established conceptual step (diamonds defined from
  causal structure, ch02:392-396) + charter rule application (hard invariant).
- "Reading II = current Problem A": established from appH:47-48, 63, 220-268.
- Counterfactual claims about what F/N/E computations would look like under the new ontology: reasoned from
  the recorded missing steps (appH:2873-2880, 4758-4765, 2635-2644); classified as conditional analysis, not
  established no-go for any *specific* new model (none was given in the feedback to check).

## 3. Honest negation (the as-stated verdict), and the conditional route

**Negation (bounded, with hypothesis class).** Against the hypothesis class = {the feedback as stated: a
core restructuring in which the microscopic ontology is operator algebras of pre-given causal diamonds,
Reading I}: the restructuring cannot advance or close any current critical-path target. Obstruction chain:
(i) diamonds require the emergent metric's causal structure (ch02:392-396; ch06:91), so Reading I presupposes
spacetime structure — excluded by the hard emergence invariant; (ii) the region-algebra assignment requires
the map ch06:129 makes available only "after the dictionary" — the gap relocates and enlarges; (iii) even if
adopted, criterion item 1 pre-bars it ("Renaming the same map does not meet this item", ch17:706) and the
imposed-premise clause caps it at "at most a scope-limited model ... never the matrix-derived label"
(ch17:742-745), the outcome already adjudicated for the milder D2 move (ch17:336, 344, 737-741); (iv) B and N
are dissolved by destroying their hypotheses (appH:782-791, 4758-4765), which rule 3 records as leaving the
original targets OPEN. Relaxations that would remove the negation: none inside Reading I. The single
hypothesis-class change that yields a viable route is Reading II (diamonds as derived output), whose first
required derivation is stated below — and which is the current Problem A program.

**No STRUCTURAL package is filed this round** (advisory round; and Reading I is excluded rather than
routable). If the author wishes to route the *viable* content, the shape of a future STRUCTURAL — author-only
package would be (outline only, no manuscript text authored here):

1. Keep Presentation A and every emergence commitment unchanged; **add** a definition (not a replacement):
   the candidate chart-free cut net generated by the \(P_\psi\)-type projections of appH:220-268, extended
   beyond the recorded rank-two cuts, with the ledger's existing caveat that identification of a cut with an
   emergent region is what ass:emergent-op would supply.
2. First derivation target (this is the package's whole value): prove closure/covariance properties of the
   cut net (compatibility with Boolean operations on cuts; matrix-gauge covariance), then prove — or produce
   the first nontrivial example, e.g. in the quadratic model where both sides are computable — that the
   condensate state restricted to a nested pair of cuts generates a half-sided modular inclusion, computing
   its modular operator and comparing with \(K_0\). This attacks appH:47-48's named missing step; it does not
   presuppose it.
3. Honest status labels under such a package: Problem A stays OPEN; a quadratic-model example is at most a
   conditional result (the existing quadratic-transfer no-go at ch03:360-364 must be engaged, not ignored);
   D, B, E, F, N, G labels untouched; per rule 3, no label moves unless a derivation for the stated scope
   exists.
4. Manuscript passages that would be touched: an addendum paragraph in appH §Problem A next to the cuts
   record (appH:220-268), and nothing else — specifically not ch03:66-85, not ass:dictionary, not ch17.
   This is the smallest surface the mission supports. If the author instead wants the feedback's literal
   Reading I discussed in the book, the only manuscript-honest landing is an expanded D2-style scope note
   naming it as a different, excluded programme — which requires an author decision and nothing else here.

## 4. Net recommendation

**Reject as stated; conditionally viable only under Z, which is the existing Problem A route.** Specifically:

- **Reject Reading I (the feedback as literally worded) because** it makes the causal structure that defines
  the diamonds fundamental (ch02:392-396; ch06:91) — excluded by the standing emergence invariant — and
  because even on its own terms it is pre-barred by the manuscript's criterion as a renaming of the map
  (ch17:704-706) and as an imposed premise (ch17:742-745), is the already-adjudicated D2 concession
  generalized (ch17:336, 344), relocates the Problem A gap (ch06:129), dissolves B and N by destroying their
  hypotheses (rule 3: original targets OPEN), and does not make F/E/N "ordinary calculations"
  (appH:2873-2880, 4758-4765, 2635-2644).
- **Conditionally viable if Z:** Z = dropping the ontology-change framing and treating "the matrix algebra is
  the diamond net" as the **target theorem** of Problem A — deriving half-sided modular inclusions from
  matrix-side data (extending the dictionary-free cut family, appH:220-268, toward appH:47-48's named missing
  step), with diamonds as the emergent output. Under Z the programme loses nothing and the feedback's
  contribution is a vocabulary improvement for stating Problem A's goal, worth at most the one-paragraph
  addendum sketched in §3. No manuscript change should be made on the basis of the feedback beyond, at the
  author's option, recording the rejection and the D2-adjacency of Reading I.
- **No status/priority/completion label change is proposed or implied** by this memo (rule 2; and none is
  expected).

## 5. What I did NOT verify

- **Full reads (this round):** `chapters/appH-microscopic-proofs.tex` L1-835 (Problem A in full; Problem B
  opening), appH:1567-1631 (D status/missing step + symmetries), appH:2607-2651 (E status + regulated-integral
  record), appH:2860-2904 (F), appH:4743-4792 (N), appH:5076-5086; `chapters/ch03-matrix-action.tex` L55-399;
  `chapters/ch04-vierbein-emergence.tex` L95-344; `chapters/ch06-entanglement-equilibrium.tex` L1-330;
  `chapters/ch17-agenda.tex` in full (incl. L647-757 re-read this round); `chapters/appB-modular.tex` L1-80;
  `chapters/ch02-preliminaries.tex` L386-409; `scratch/digest.md` in full. All quoted lines re-confirmed by
  targeted grep with line numbers this round.
- **Skimmed only (digest/label/status level):** ch01, ch05, ch07-ch16, appA, appC-appG, appI-appL, ch18. I
  therefore make **no** claim about those chapters beyond their digest/label-index entries. Falsifiability
  claims rest on ch17:752-757 and appH:5079-5086, not on ch16 read in full.
- **Not a full scan.** The claim that half-sided-inclusion/type-III/net machinery appears in `chapters/` only
  as not-derived steps is grep-anchored (patterns `half-sided|type III|type-III|Borchers|Longo|net of|Reeh|Schlieder|split property`),
  not established by reading every file; a full scan is the gatekeeper protocol 3(c) and was not run (advisory round;
  and per dispatch instruction no orchestrator scripts were run, including `make_digest.py --check` — digest
  currency is taken from the digest header read this round).
- **No external literature was fetched this round.** References to Bisognano-Wichmann (in-apparatus,
  appB:117-152), Jacobson-type entanglement equilibrium (as characterized at ch06:32-56, appB:157-168), and
  half-sided modular inclusions/Longo theory are named only as they appear in the manuscript or as standard
  context; no DOI/arXiv record was fetched or verified. "Not independently verified" applies to any external
  attribution a reader might infer.
- **No new mathematics was computed:** no model of the feedback's "preferred basis with simple modular
  Hamiltonian" exists in the feedback to check against; the relocation/dissolution findings are source-text
  derivations, and the §2(b)(4) "not ordinary" claims are conditional analysis of the recorded missing steps.
- The `proposals/NNN-slug` numbering and the reports/ placement of this memo were not resolved: writes outside
  `proposals/` are not permitted to this role (guard-enforced), so the orchestrator should copy this file to
  `reports/feedback-review-20261204/fundamentality.md` if that location is required.
