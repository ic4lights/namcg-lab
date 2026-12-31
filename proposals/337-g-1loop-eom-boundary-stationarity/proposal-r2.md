# Proposal 337-g-1loop-eom-boundary-stationarity, round 2

## Revision note (round 2)

Round 2 applies exactly the two wording corrections specified in the round-1
gatekeeper review (`review-r1.md`; verdict ACCEPT WITH REQUIRED REVISIONS, FLAGS:
RESEARCHER-DECISION). Both corrected sentences are inside the proposed insertion in
the "Proposed changes" section. Apart from this note and the title's round number,
the rest of the file is byte-identical to round 1: no mathematics, assumption,
claim, status, priority or completion label is changed, and the verification
script and its captured output are unchanged.

- **Correction 1 — the "supplies no boundary" sentence of the insertion.** The old
  wording "... available only through Assumption~\ref{ass:dictionary}, which is
  missing step~(i), and ..." left "which" dangling and conflated the retained
  assumption `ass:dictionary` with missing step (i). The corrected sentence states
  that the boundary `dM` is available only through the infrared dictionary of
  `ass:dictionary`; that deriving the identification of a Presentation-A boundary
  cut with `dM` that would replace this dictionary is missing step (i), which is
  gated by Problem A; and that the reduction of the cut entropy to `eq:Sent-exp`
  is a dictionary identification that is not derived.
- **Correction 2 — the closing sentence of the insertion.** The old wording
  "... remains the microscopic-dynamics input of missing step (i), and ..." reads
  as "an input to (i)" and reverses the central dependency. The corrected sentence
  states that missing step (iii) remains the microscopic-dynamics input, gated
  upstream by missing step (i), and that Problem G remains open and PROGRAMME
  CONDITIONAL, matching the corpus gating direction (appH L10040–10042), the 336
  record, and the frontier gate `gate_1_problem_A`.

The review's third finding (minor, optional: hard-coded controls C2, D2, E2 and the
commuting-symbol check E1 in `verify_337_r1.py`) required no action and is left
unchanged; the round-1 verification output remains valid as captured.

## Result

The G.1loop-eom route — boundary stationarity read as one-loop equation-of-motion
stationarity on the product background `M x K`, following the Kumar–Steinacker
(arXiv:2312.01317, bib `KumarSteinacker2023`) template — **cannot derive the
stationarity condition `eq:bdy-EE` (G-derived Missing-step item (iii)) within the
corpus.** The obstruction is a bulk/boundary type mismatch, not a missing
computation:

1. The part of the one-loop effective action on the product background that carries
   two derivatives on `M` and depends on `K` is the **bulk** functional
   (appH L9787–9793)
   `Gamma_2 = -(1/32 pi^2) int_M ((1/6) W_R rho R[g_rho] + W_X rho^2 X)`.
   Its variation with respect to the bulk metric `g_rho` is a **four-dimensional
   field equation on `M`**. The target `eq:bdy-EE` is instead a **three-dimensional
   trace condition `h_ij pi^ij = 0` on a boundary**, built from the boundary stress
   `eq:BY`, whose last term is the boundary entropy density of `eq:Sent-exp`.
2. The product-background computation supplies **no boundary**: the boundary `dM` of
   the emergent spacetime is available only through the infrared dictionary of
   `ass:dictionary` (appH L10014–10016), and the matrix-derived route through
   `ass:Sent-density` depends on Problem A (appH L10040–10042). Supplying a boundary
   block on which to restrict the variation is exactly Missing-step item (i), gated
   upstream by Problem A.
3. Both recorded caveats are confirmed against the corpus (Research and reasoning,
   R2): (a) the factorisation is for a fuzzy space `K` **not required to solve the
   equations of motion** (appH L9799), so the template's stationarity cannot be
   inherited; (b) NAMCG's statements set `C_{mu nu lambda}=0` in `eq:Smatrix`
   (ch03 L150–153; appH L8237 and passim), so the KS anharmonicity source — which
   comes from the template's classical Yang–Mills-type term — is **absent** from the
   NAMCG class.

The route therefore supplies the **bulk** part of the induced dynamics (the induced
Einstein equation, already recorded in the corpus) but **not** the boundary
stationarity. Missing step (iii) remains the microscopic-dynamics input of Missing
step (i); Problem G remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No status,
priority or completion label is changed. This is a bounded negative on a route the
frontier records as `state: untried`; it redirects item (iii) back to its true
gating step, item (i) / Problem A.

## Target and status

- **Target.** Frontier edge `G.1loop-eom` (`reports/graph/frontier.yaml` L11455–11469),
  named_as "SME R3: boundary stationarity as one-loop EOM stationarity
  (Kumar-Steinacker 2312.01317 template) on the product background". `requires_symbols`:
  "one-loop effective action on the product background", "variation restricted to the
  boundary block". `state: untried`, `dispatchable_now: yes`, `rank: 22`. This is
  avenue (2) of the post-336 ranked open avenues recorded in `reports/ledger.md`.
- **Problem-ledger status (from `chapters/appH-microscopic-proofs.tex`, Problem G
  section, label `sec:status-G`, L9985).** Ledger label (L9987–9991):
  "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."
  Missing-step items (i)–(iv) at L10089–10100; item (iii) at L10096–97 is "a derivation
  of the stationarity condition `eq:bdy-EE` of Assumption `ass:bdy-EE`". The 336 record
  (L10102–10106) established the two readings of `eq:bdy-EE` and the emptiness of the
  first-law route, and closed L10106 with "Missing step (iii) is the
  microscopic-dynamics input itself. It remains OPEN, no assumption is discharged, and
  Problem G remains open and PROGRAMME CONDITIONAL."
- **Original target of item (iii).** A derivation, from the matrix theory, of the
  stationarity condition `eq:bdy-EE` (`h_ij pi^ij = 0` of ch12 L189–192) for the
  boundary stress `eq:BY` (ch12 L171–179), i.e. a dynamical condition on the geometric
  boundary block (336, L10103).
- **Dependencies.** Item (iii) depends on item (i) (the Presentation-A cut <-> `dM`
  identification) and on the boundary entropy density of items (i)–(ii); the matrix-derived
  route through `ass:Sent-density` depends on Problem A (appH L10040–10042).
- **Classification.** PROGRAMME-CONDITIONAL target; this package returns a bounded
  negative and structural data, not a derivation.

**Frontier gate note (flagged, not resolved).** The frontier's `gate_1_problem_A`
records that every G-derived edge ranks below the Problem A edges ("RULE 2 BINDS
G-DERIVED BEHIND PROBLEM A"). The orchestrator nevertheless dispatched the G-derived
avenue list (including G.1loop-eom) for this package. The finding below is consistent
with that gate: G.1loop-eom is dispatchable but its success criterion is gated on
item (i) / Problem A, so the result reinforces rather than contradicts gate_1.

## Source reading

**digest + targeted reads.** Read in full: `scratch/digest.md`; the Problem G ledger
section and Missing-step / 336 / bounded-obstruction paragraphs
(`chapters/appH-microscopic-proofs.tex` L9984–10139, L10080–10139); the product-background
factorisation and the conjugate-coordinate / scale-of-K passages (appH L9778–9856,
L9905–9918); the matrix action `eq:Smatrix` (ch03 L140–169); the HBEV boundary stress,
`ass:bdy-EE`, `eq:bdy-EE` and `thm:Leff` (ch12 L160–214); frontier edge `G.1loop-eom`
and neighbours (frontier.yaml L11455–11499); the R3 lead verbatim
(`reports/sme-scout-20261114-0154.md` L20) and the Kumar–Steinacker verification records
(sme-scout-20261213-0239.md L126; sme-scout-20261211-1156.md L39). Bib record
`KumarSteinacker2023` confirmed present in `bib/namcg.bib` L405–412 (eprint 2312.01317);
`scripts/citecheck.py` returned `NETWORK-ERROR arxiv 2312.01317 unreachable` in this
environment, so the arXiv record was **not** re-reached this session; the abstract-level
content is taken from the SME scout records, which mark it "abstract read". `label_index.py`
confirms `eq:bdy-EE` (defined ch12 L190) and `ass:bdy-EE` (defined ch12 L185) and lists
their use sites. Digest status: appH and ch12 marked CHANGED, `dirty-chapters: yes`; the
passages relied on were re-read directly, not taken from the digest.

## Research and reasoning

### R1. What the route asks, and the object it must vary

The R3 lead (sme-scout-20261114-0154.md L20) asks: "derive the one-loop effective
action on the product background and show its variation restricted to the boundary
block reproduces `eq:bdy-EE` — i.e. boundary stationarity as one-loop EOM
stationarity." The two-derivative, K-dependent part of the one-loop effective action on
the product background is recorded exactly (appH L9787–9793):

```
Gamma_2 = -(1/32 pi^2) int_M ( (1/6) W_R rho R[g_rho] + W_X rho^2 X ),
W_R = int_0^inf (ds/s^2)(v^K - tau^K)(s),  W_X = -(1/8) int_0^inf (ds/s^2) tau^K(s).
```

This is an integral over `M` only — a bulk functional of the induced metric `g_rho` on
the base. The corpus closing statement (appH L9799) is explicit that these are "for the
Poisson limit on `M`, one loop, ... a fuzzy space `K` that is not required to solve the
equations of motion", and that they "do not construct `K` or fix the sign of `W_R`".
There is no boundary in this construction: `M x K` is a product with a compact fibre,
and the heat-trace/factorisation is taken over the whole of `M`.

### R2. The two recorded caveats, confirmed against the corpus

**Caveat (a) — stationarity cannot be inherited.** The KS template's derivation varies
the one-loop action around a background that solves the IKKT equations of motion, so the
first variation vanishes and the modified Einstein equations follow from the second
structure. NAMCG's product-background factorisation is explicitly for "a fuzzy space `K`
that is not required to solve the equations of motion" (appH L9799). The "stationarity
is inherited" step of the template therefore has no NAMCG counterpart: it would have to
be proven afresh for NAMCG's measure and supplied content (`ass:Sent-density`), which is
not available. This is the caveat recorded in the frontier `missing_inputs` field
(L11461) and in the R3 lead; it is confirmed by appH L9799.

**Caveat (b) — the anharmonicity source is absent.** The KS modified Einstein equations
carry an anharmonicity tensor `C_{mu nu}` generated by the classical Yang–Mills-type
(cubic) term of the IKKT action (sme-scout-20261015-1110.md L251: the YM action
`S_YM = -int sqrt(G) rho^{-2} FF` "cannot be written as a local functional of the frame,
and its variation defines an anharmonicity tensor C"). In NAMCG the cubic term is
`(1/3!) Tr(C_{mu nu lambda}[X^mu,X^nu]X^lambda)` in `eq:Smatrix` (ch03 L150–153), and the
NAMCG class **sets `C_{mu nu lambda}=0`** (appH L178, L1357, L8237, L8259, L8308, L8431,
L9517 and passim). At `C_{mu nu lambda}=0` the cubic term vanishes identically
(verification check E1), so the anharmonicity source that the template promotes is
absent from the NAMCG two-derivative sector. NAMCG's one-loop induced action carries the
dilaton (`phi`, via the Lichnerowicz reduction, appH L9844) and the axial torsion, but
not the anharmonicity tensor. Confronting the template's extra terms against NAMCG's
therefore yields: dilaton present, axial torsion present, anharmonicity absent.

### R3. The bulk/boundary type mismatch (the decisive obstruction)

`eq:bdy-EE` is `h_ij pi^ij = 0`, a scalar obtained by tracing the boundary stress
`eq:BY` over the induced metric `h_ij` of a **three-dimensional boundary**. The boundary
stress contains, besides the Brown–York part `(1/8 pi G)(K^ij - K h^ij)`, the boundary
entropy density term `-(2/sqrt|h|) delta S_ent / delta h_ij` (ch12 L177–178), where
`S_ent` is the three-dimensional boundary entropy density of `eq:Sent-exp`
(`alpha_0 Lambda_UV^3`, mass dimension 3).

The bulk functional `Gamma_2` is a **four-dimensional** integral of a dimension-four
Lagrangian density. Varying it with respect to `g_rho` produces the four-dimensional
Einstein-tensor density (verification checks C1–C2: the trace of the Einstein tensor is
the bulk scalar `-R`), plus — only if a boundary term such as GHY is present — a boundary
stress. The product-background construction has no boundary term: `dM` is not part of the
setup. Consequently:

- The stationarity `delta Gamma_2 / delta g_rho = 0` is a **bulk** equation (4d tensor);
  it is the induced Einstein equation, already recorded in the corpus.
- `eq:bdy-EE` is a **boundary** equation (3d trace) that additionally requires the
  boundary entropy density `S_ent`.

A codimension-one boundary density (`[S_ent]=3`) cannot be produced by the variation of a
four-dimensional bulk functional (`[bulk density]=4`) without a boundary term the bulk
computation does not supply (verification check F1). The "variation restricted to the
boundary block" that the R3 lead requires has no object to act on in the product
background: there is no boundary block, and `grep` confirms "variation restricted" /
"restricted to the boundary" appear nowhere in `chapters/` (they exist only in the
frontier/SME lead).

### R4. Relaxations explored (no-go is a fork, not a stop)

Listing each hypothesis the obstruction depends on and the relaxation that could remove
it:

| # | Hypothesis the obstruction uses | Relaxation that could remove it | Outcome within the corpus |
|---|---|---|---|
| 1 | No boundary in `M x K` | Supply a boundary block and restrict the variation to it | This **is** Missing-step item (i) (cut <-> `dM`), gated by Problem A (appH L10014–10016, L10040–10042). Not available. |
| 2 | `K` not required to solve EOMs | Require `K` to solve the EOMs (as in KS) | Fixes the scale of `K` (the `chi` potential, appH L9912), but the one-loop functional is flat along `delta(ln chi) = (1/2) delta(ln lambda)` (appH L9910; verification checks D1–D2), so it selects no preferred boundary; it addresses the fibre scale, not `dM`. Does not produce `eq:bdy-EE`. |
| 3 | `C_{mu nu lambda}=0` | Keep the anharmonicity source (external YM input) | External input, not in the NAMCG class; and the anharmonicity tensor is a **bulk** object, so keeping it still yields a bulk equation, not a boundary condition. |
| 4 | Vary only the bulk metric | Vary with respect to the boundary metric `h_ij` | Requires a boundary `dM` with induced metric and extrinsic curvature; absent from the product setup (same as #1). |
| 5 | Bulk functional carries no `S_ent` | Supply `S_ent` from the cut | This is Missing-step items (i)–(ii), gated by Problem A. Not available. |

Every relaxation that could remove the obstruction is itself Missing-step item (i) (or
items (i)–(ii)), gated upstream by Problem A. No relaxation available within the corpus
produces the boundary condition. The no-go is therefore bounded by exactly the
hypotheses already named in the frontier `missing_inputs` and the R3 caveats, and its
key relaxation is the item (i) / Problem A gate.

### R5. What positive data the route does yield

The one-loop EOM stationarity on the product background does establish the **bulk**
induced Einstein equation with the induced tensor coefficient `c_T = (1/6)W_R - 4 W_X`
(appH L9793) and the dilaton/axial-torsion content (appH L9844). This is the bulk half of
the stationarity structure and is already in the corpus; this package confirms it but adds
nothing new there. The new content is the precise localisation of the obstruction: the
boundary stationarity `eq:bdy-EE` is **not** the stationarity of the bulk product-background
functional, and the gap is the codimension-one boundary data of items (i)–(ii).

### R6. Comparison with the original target

The original target of item (iii) is a derivation of `eq:bdy-EE` from the matrix theory.
This package does not supply it. It supplies a bounded negative that (i) closes off the
KS-template route as a source of `eq:bdy-EE`, (ii) confirms both recorded caveats with
corpus references, and (iii) re-grounds item (iii) on its true gating step, item (i) /
Problem A. The target remains OPEN.

## Claim classification

- **Established (exact algebra / identity, verified):** the trace identity
  `h_ij pi^ij = -K/(4 pi G_eff) - tau` and `h_ij pi^ij = 0 <=> K = -4 pi G_eff tau`
  (checks A1–A3); the displayed/literal reading algebra and their conjunction `pi^ij=0`
  (checks B1–B3, re-verifying the 336 record); the flat direction `delta(ln chi) =
  (1/2) delta(ln lambda)` of the one-loop functional (checks D1–D1b, matching appH L9910);
  the vanishing of the cubic term at `C_{mu nu lambda}=0` (check E1); the dimensional
  mismatch `[S_ent]=3` vs `[bulk density]=4` (check F1).
- **Established (corpus citation):** the bulk form of `Gamma_2` and `W_R`, `W_X`
  (appH L9787–9793); "K not required to solve the equations of motion" (appH L9799);
  `C_{mu nu lambda}=0` in the NAMCG class (ch03 L150–153; appH L8237 etc.); `dM` available
  only through `ass:dictionary` (appH L10014–10016); the matrix-derived route depends on
  Problem A (appH L10040–10042); Missing-step items (i)–(iv) (appH L10089–10100).
- **Conditional result:** the bulk/boundary type mismatch is a structural statement about
  the variational type of `Gamma_2` versus `eq:bdy-EE`; it is exact within the stated
  product-background, Poisson-limit, one-loop hypotheses and does not extend to a
  non-product background, Moyal corrections, a finite fibre, or a boundary-augmented
  construction (none of which is in the corpus).
- **Input / not independently verified:** the abstract-level content of arXiv:2312.01317
  (dilaton/axion + anharmonicity tensor) is taken from the SME scout records ("abstract
  read"); the arXiv record was not re-reached this session (`citecheck` NETWORK-ERROR).
- **Unresolved:** Missing step (iii) itself; Missing step (i) / Problem A, which gates it.

## Proposed changes

One proposed insertion, in `chapters/appH-microscopic-proofs.tex`, immediately after the
336 "Tube geometry" paragraph (which ends at L10106) and before the "Relative entropy of
a cut state" paragraph (L10108). This keeps the item (iii) stationarity discussion
together. The insertion records the bounded negative and the two confirmed caveats as
structural data; it closes nothing and changes no label.

**Anchor (occurs once, confirmed by search):** the last sentence of the 336 "Tube
geometry" paragraph,
`Missing step (iii) is the microscopic-dynamics input itself. It remains OPEN, no
assumption is discharged, and Problem~G remains open and PROGRAMME CONDITIONAL.`
The insertion is placed after this sentence and its following blank line, i.e. it replaces
the blank line between L10106 and L10108 with the new paragraph plus a blank line. The
"Relative entropy of a cut state against a Gaussian reference" paragraph and everything
after it are kept unchanged.

```latex
\paragraph{One-loop effective-action stationarity on the product background is a bulk
condition, not the boundary stationarity (structural data; bounded no-go).}
The route that reads~\eqref{eq:bdy-EE} as the one-loop equation of motion on the product
background~\(M\times K\), following the template of~\cite{KumarSteinacker2023}, was
examined for missing step~(iii). The part of the one-loop effective action with two
derivatives on~\(M\) that depends on~\(K\) is the bulk functional recorded in the
product-background factorisation,
\[
  -\frac1{32\pi^2}\int_M\Bigl(\tfrac16W_R\,\rho R[g_\rho]+W_X\,\rho^2X\Bigr),
\]
whose variation with respect to the bulk metric~\(g_\rho\) is a four-dimensional field
equation on~\(M\). Condition~\eqref{eq:bdy-EE} is instead a three-dimensional trace
\(h_{ij}\pi^{ij}=0\) on a boundary, built from the boundary stress~\eqref{eq:BY}, whose
last term is the boundary entropy density of~\eqref{eq:Sent-exp}. The
product-background computation supplies no boundary: \(\partial M\) is available only
through the infrared dictionary of Assumption~\ref{ass:dictionary}, and deriving the
identification of a Presentation-A boundary cut with \(\partial M\) that would replace
this dictionary is missing step~(i), which is gated by Problem~A; the reduction of
the cut entropy to~\eqref{eq:Sent-exp} is a dictionary identification that is not
derived. Two recorded obstructions apply. The factorisation is for a fuzzy space~\(K\)
not required to solve the equations of motion, so the template's stationarity cannot be
inherited; and the statements of this appendix set~\(C_{\mu\nu\lambda}=0\)
in~\eqref{eq:Smatrix}, so the anharmonicity source of the template, which comes from its
Yang--Mills-type term, is absent. The one-loop equation of motion therefore supplies the
bulk induced dynamics but not the boundary stationarity~\eqref{eq:bdy-EE}; missing
step~(iii) remains the microscopic-dynamics input, gated upstream by missing step~(i),
and Problem~G remains open and PROGRAMME CONDITIONAL.
```

**Labels referenced (all verified to exist):** `eq:bdy-EE` (ch12 L190), `eq:BY`
(ch12 L172), `eq:Sent-exp` (ch12), `ass:dictionary`, `eq:Smatrix` (ch03 L143),
`KumarSteinacker2023` (bib L405). No new label is introduced, so no duplicate-label risk.
Right-margin discipline: the only display is a short multline-free `\[ ... \]`; all inline
math is single symbols or short references, so no Overfull hbox above 2pt is expected. A
scratch compile certificate should be produced by the integrator before merging (this
proposal folder cannot build inside the repository).

**Stale passages elsewhere:** none. The frontier `closure_note` for `G.1loop-eom` cites
"appH L8392-8393" for item (iii), which is stale (live: L10095–10096); this is recorded in
the frontier `stale_pointer_register` and is not a manuscript change. No manuscript
passage is contradicted by this package.

## Verification scripts

- `proposals/337-g-1loop-eom-boundary-stationarity/verify_337_r1.py` — sympy checks of the
  trace identity (A), the reading algebra (B), the bulk variational type (C), the flat
  direction (D), the vanishing cubic term at `C=0` (E), and the dimensional mismatch (F).
- `proposals/337-g-1loop-eom-boundary-stationarity/output_verify_337_r1.txt` — captured
  run output.

**Reproduction pack.**
- Re-run command: `python -I proposals/337-g-1loop-eom-boundary-stationarity/verify_337_r1.py`
  (Python 3 with sympy 1.14.0; run from the repository root).
- Expected invariant output: `14 PASS, 0 FAIL` and a final line `ALL CHECKS PASS`.
  Key invariants: `A1: h_ij(K^ij-Kh^ij) = -2*K`; `A3: K = -4*pi*G*tau`;
  `B3: solve([-Pf+3Q=0, P=0]) = [{Pn: 0, Qn: 0}]`; `C1: g^munu(R_munu - 1/2 g_munu R) = -R`;
  `D1: d/dt (chi^2/lambda) along lambda->e^t lambda, chi->e^{t/2} chi = 0`;
  `E1: cubic term at C=0 = 0`; `F1: [S_ent]=3, [bulk dens]=4`.
- The script uses only `sympy` and standard library; no repository imports; `-I` isolates
  the interpreter from untrusted site packages.

## Decisions Taken

- **D1. Target choice.** Chose avenue (2), G.1loop-eom, over avenues (1) S4, (3) cut-state
  Sigma(epsilon), (4) reading question R1. Reason: (1) and (3) are gated upstream by item
  (i) / Problem A and cannot be advanced independently; (4) is author-gated. Only (2) is
  dispatchable and was recorded by the orchestrator as "the nearest dispatchable
  positive-aimed lead". Rejected alternative: attacking item (i) / Problem A directly —
  out of scope for this dispatch, which named the G-derived avenue list.
- **D2. Report the bounded negative rather than force a derivation.** The bulk/boundary
  type mismatch is structural, not a gap in computation; forcing a derivation would
  require supplying a boundary block, which is item (i). Rejected alternative: extending
  the product-background computation to a boundary-augmented setup — no such construction
  exists in the corpus and it would introduce non-emergent boundary data.
- **D3. Scope of the no-go.** The no-go is scoped to the product-background, Poisson-limit,
  one-loop, `C_{mu nu lambda}=0` hypotheses exactly as named in the corpus; it is not
  asserted for non-product backgrounds, Moyal corrections, a finite fibre, or a
  boundary-augmented construction. Rejected alternative: a broader no-go — not supported by
  the corpus and would overstate the result.
- **D4. Propose a minimal insertion.** A single structural-data paragraph is proposed so
  the route investigation and both caveats are preserved in the corpus and a future agent
  does not re-attempt the route without the data. The insertion is clearly labelled
  "bounded no-go" and closes nothing. Rejected alternative: no insertion — would leave the
  route investigation only in this proposal folder, risking a repeated dispatch.
- **D5. No label changes.** Status/priority/completion labels are untouched; the insertion
  ends with the existing "Problem G remains open and PROGRAMME CONDITIONAL" formulation.

## Milestone assessment

**Routine.** No MILESTONE.md trigger fires. The package is a bounded negative on a
dispatched route; it does not derive a critical-path step, does not close a missing step,
and introduces no new core object. It is consistent with, and reinforces, the frontier
gate `gate_1_problem_A` (G-derived edges rank below Problem A edges).

## Status-label recommendation

The critical-path list derived from the current Chapter 17 criterion and the
problem-ledger appendix is A, B, C, D1, E, F, G-derived, N (full-GR / matrix-derived
scope). This package changes **no** label. Problem G remains OPEN / CRITICAL PATH /
PROGRAMME CONDITIONAL; Missing step (iii) remains OPEN. No label change is recommended.

## Author decision needed

None. The target choice, the report of the bounded negative, the scope of the no-go and
the minimal insertion are all within the researcher's remit and favour the infrared /
full-GR derivation by honestly localising item (iii) to its gating step. No core
assumption, scope statement or label is altered.

## Remaining open step

To close Missing step (iii) (the original target), the following is still required, in
order:
1. **Item (i):** a derivation, not a retained dictionary, of the identification between a
   Presentation-A boundary cut and `dM` under which the cut entropy becomes the local
   density `eq:Sent-exp` (appH L10091–10093). This is gated by Problem A.
2. **Boundary entropy density:** the interacting condensate sector carrying `alpha_1`,
   `alpha_2` (item (ii)), so that the boundary entropy density `S_ent` entering `eq:BY`
   is derived rather than assumed.
3. **Boundary stationarity:** only once (1) and (2) supply a boundary block and a boundary
   entropy density can the stationarity of the (bulk+boundary) effective action be varied
   with respect to `h_ij` to test whether it yields `eq:bdy-EE`. The present package shows
   the bulk-only part cannot.

The gating upstream problem is therefore Problem A (item (i)); findings that transfer
there: the bulk/boundary type mismatch and the confirmation that the KS-template
stationarity is not inheritable (both recorded above), which tell a Problem-A effort that
the boundary block it constructs must carry a dynamical stationarity condition, not merely
an entropy density.

## Special instructions for the gatekeeper

- **Scope limits.** The no-go is scoped to the product-background, Poisson-limit,
  one-loop, `C_{mu nu lambda}=0` hypotheses. Do not read it as a statement about
  non-product backgrounds, Moyal corrections, a finite fibre, or any boundary-augmented
  construction; none is in the corpus.
- **What must not be asserted.** That `eq:bdy-EE` is false, or that item (iii) is
  impossible, or that Problem A is closed. The package asserts only that the specific
  KS-template bulk route cannot supply the boundary condition within the corpus.
- **What to re-check.** (i) The bulk form of `Gamma_2` and the claim that it has no boundary
  term in the product setup (appH L9787–9799). (ii) The two caveats: appH L9799 (K not
  required to solve EOMs) and `C_{mu nu lambda}=0` (ch03 L150–153; appH L8237 etc.).
  (iii) The verification script and its 14/14 output. (iv) The anchor uniqueness for the
  proposed insertion. (v) The bib record `KumarSteinacker2023` (present; arXiv not
  re-reached this session).
- **Right-margin.** The proposed insertion adds one short display and only short inline
  math; a scratch compile certificate (out-of-repo) should confirm no Overfull hbox above
  2pt before merging.