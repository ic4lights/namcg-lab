# Proposal 345-momenta-state-centre-beyond-first-order, round 1

Dispatched 2026-12-31 as the NAMCG-Lab researcher, round K=1, on branch `local/gpu`
(read-only git; nothing committed; the author commits). Target: pathfinder frontier
edge `A.beyond-first-order-algebra-all-orders`, avenue 1 of the gatekeeper r2 ranked
list of proposal 344 -- "the momenta/state/centre ingredients beyond first order",
on the critical path to `ass:dictionary` (Problem A, route-(b) Missing-step
sub-problem 1). Deliverables in this folder: `proposal-r1.md`, `verify_345_r1.py`
(the verification pack), `output_verify_345_r1.txt` (its persisted run), the payload
skeleton `make_payload_345_r1.py` + `payload_src_345_r1.tex` + `appH-spliced-345-r1.tex`
+ `output_make_payload_345_r1.txt`, and the out-of-repo compile certificate
`output_cert_345_r1.txt`. No file outside this folder was created or modified.

## Result

Within the constant-\(\theta_0\) Darboux class, and continuing the 343/344
every-order formal continuation, this package records and machine-verifies the
Presentation-A ingredients **beyond first order in \(\epsilon\)**: the dressed slice
graph height \(H_n\), the inverse map \(u_n\) (two independent routes plus the
transport-composition form \(\partial_\epsilon G_\epsilon=-V_\epsilon\circ G_\epsilon\)),
the induced one-particle density \(\rho_\epsilon\) and the inverse-map Jacobian
\(J_\epsilon\), the boundary flux \(X_\epsilon^{\mu\beta}\) with \(\operatorname{div}X_\epsilon=0\)
coefficient-wise and the density-weighted adjoint bulk term \(B^\mu\), and the
state-cut part of the 344 extraction \([\epsilon^k]I=(1/k!)\oint Z_k(0)\cdot n\,d\sigma\)
verified by direct pullback against exact region integrals, together with the
fixed-density tooth \([\epsilon^2]I(f_0+\epsilon f_1)=\tfrac1{2!}\oint Z_2(0,f_0)\cdot n
-\oint f_1(v_1\cdot n)\,d\sigma\).

Every statement is a **formal power series in \(\epsilon\) with polynomial
coefficients**; no existence, convergence or self-adjointness is established, the
order-\(\epsilon^3\) symbol is a formal coefficient only, the state of the Gaussian
action about \(X\) is not constructed, the electric centre is not extended, nonconstant
backgrounds are not addressed, the identification sub-problem is not addressed, and
Assumption~\ref{ass:dictionary} is not derived. **Problem A is not closed by any part
of this package.** It remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

The verification pack `verify_345_r1.py` runs 149 checks across five witnesses (two
2D Darboux-class lifts with full star data, one 3D, one 4D off-default, and one
synthetic symbol-data witness with no star machinery), four exact region-integral
cross-checks against scipy, and injected teeth/positive controls; the persisted run
ends `SUMMARY: ALL CHECKS PASS (149)` with `EXIT=0`. The payload generator reports
`payload guards: CLEAN`, 22 fired positive controls, POST\(-\)PRE \(=\) INS bytes
exactly, and the out-of-repo compile certificate reports `CERT PASS` (0 undefined
references/citations, 0 Overfull \hbox above 2pt).

## Target and status

**Problem.** Problem A, the infrared dictionary, route-(b) Missing-step
sub-problem 1: constructing the Presentation-A algebra of Definition~\ref{def:rhoD}
on nonconstant backgrounds "with its slice, canonical momenta, state and centre"
(appH L4039-4041), and the error-controlled identification (sub-problem 2).

**Exact current status (re-read live this session).** The problem-ledger appendix
`chapters/appH-microscopic-proofs.tex` L15-24 (`\paragraph{Ledger label.}` under
`\section{Problem A: infrared dictionary}`, label `sec:status-A`) records:
"Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
PROGRAMME CONDITIONAL. The target is the Problem~A item of
Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary} derived, or the chains
of the other critical-path problems re-derived without invoking it. Neither is
achieved." Chapter 17 (`chapters/ch17-agenda.tex` L387-402,
`\paragraph{Problem A: the infrared dictionary.}`) records "OPEN; CRITICAL PATH for
the matrix-derived label" and the dictionary map \([\hat X_\mu,\Phi]\leftrightarrow
i\Theta_{\mu\nu}D^\nu\Phi\) (Equation~\eqref{eq:dict-again}) plus higher-derivative
corrections, with a derivation required to specify the Hilbert space, Weyl map,
continuum limit and error at each order in \(\Theta\). The two sources agree; no
discrepancy.

**Original target.** The full target is a derivation of Assumption~\ref{ass:dictionary}
from the matrix model (route (a)), or a re-derivation of the other critical-path
chains without it (route (b)). Route (b) for the chains using the Presentation-A
algebra of Definition~\ref{def:rhoD} splits into sub-problem 1 (construct that
algebra on nonconstant backgrounds: slice, canonical momenta, state, centre) and
sub-problem 2 (the error-controlled identification with \(H_D\) or
\(U_{\mathrm{ent}}\)). This package addresses the **beyond-first-order ingredient
data** for sub-problem 1 within the constant-\(\theta_0\) Darboux class; it is
"derivation-grade input to the chain, not a step of it" in the language of the
325/326 ledger records, and it closes nothing.

**Dependencies.** The 343 paragraph (second-order momenta/density/centre), the 344
paragraph (every-order dressed symbol and dressed cut), and the 325/326 records
(first-order Presentation-A algebra on nonconstant backgrounds within the Darboux
class; ledger ordinals 232, 233) are the upstream corpus. This package reuses the
344 notation (\(X,E,\sigma,v_1,w,V_\epsilon,Z_k\), the symbol formula, the transport
and boundary recursions, the extraction) and extends the ingredient recursions beyond
first order. The gating unresolved step for route (a) is `ass:dictionary` itself
(344 r2 review L88); nothing here derives it.

**Classification: PROGRAMME-CONDITIONAL.** The package is a bounded formal-continuation
data record inside an existing class.

## Target verification

Re-derived from the three live sources this session (frontier records treated as
pointers with src, never authority):

- `reports/graph/frontier.yaml` carries the edge `A.beyond-first-order-algebra-all-orders`
  annotated "ATTEMPTED AND INTEGRATED ... by proposals/344 ... INTEGRATED at ledger
  ordinal 241 ... with its dispatch token RETAINED at attempted-open (post341/342/343
  precedent) ... and the three ranked avenues of the granting review r2 (1 momenta/state/centre
  ingredients beyond first order, on the critical path to ass:dictionary, the gating
  unresolved step for route (a); 2 the Presentation-A algebra of def:rhoD beyond first
  order; 3 the D2 3D/4D extension, recorded as [deprioritized])". This package pursues
  avenue 1.
- `proposals/344-every-order-dressed-symbol-cut/review-r2.md` L86-92 ranks avenue 1
  "Most promising -- the momenta/state/centre ingredients beyond first order ... on
  the critical path to `ass:dictionary`"; L96 records 344 integrated "at ledger
  ordinal 241" from spliced sha1 `30f44f5f...` / 1,847,715 B -- byte-identical to the
  PRE pin re-verified live this session for this package. Avenue 3 (the D2 3D/4D
  extension) is explicitly deprioritized by the derivation-first directive and is not
  pursued here.
- `reports/ledger.md`: the live series now keys entries on the package slug
  (`## 337` ... `## 344-every-order-dressed-symbol-cut - ACCEPTED AND INTEGRATED`);
  the latest integrated package is 344. The orchestrator's integration-ordinal counter
  is distinct (344 -> 241), so this package is proposed at **integration ordinal 242**,
  round 1, matching the dispatch. (The earlier `## NNN` counter stopped at `## 233` /
  package 326 with "next free ledger ordinal 234"; that counter is superseded by the
  package-slug headers and is not used here.)
- Problem A status/priority/completion confirmed unchanged (appH L15-24; ch17
  L387-402). Spacetime and the metric remain emergent; no route here introduces a
  fundamental non-emergent spacetime or metric.

No discrepancy between the frontier, the granting review, the ledger and the agenda
affects the target. The designated target is confirmed.

## Source reading

**Digest + targeted reads.** `scratch/digest.md` head is `a3ed08de5781...`, matching
the current git HEAD `a3ed08d`; per the standing note `make_digest --check` is vacuous
on this permanently-dirty tree, so the digest is used for navigation only and every
load-bearing passage below was read in full from the live files. Unreadable files:
none.

Targeted full reads this session:

- `chapters/appH-microscopic-proofs.tex` L1-30 (Problem A ledger label), L4015-4061
  (the 344 paragraph end, the unique two-line "Missing step." anchor, and the
  route-(a) supply-verdicts paragraph), and the state/centre wording at L2296, L2451,
  L2501 ("the state of the Gaussian action about \(X\)", "the kernel \(Q_X\) of the
  Gaussian action about \(X\)", "the electric centre", "construct the slice, the
  canonical momenta or the restricted state on nonconstant backgrounds").
- `chapters/ch17-agenda.tex` L387-402 (Problem A item), L711 (`sec:ch17-done`).
- `reports/ledger.md` L9965-9987 (ordinals 232/325 and 233/326, the first-order
  nonconstant-background five-ingredient construction and its relaxation) and the
  package-slug headers `## 337`...`## 344`.
- `proposals/344-every-order-dressed-symbol-cut/review-r2.md` L86-101 (ranked avenues,
  recommended disposition, ordinal 241), `payload_src_344_r1.tex` (full, as the style
  and notation precedent), `make_payload_344_r1.py` (full, as the generator precedent).
- `reports/graph/frontier.yaml` edge `A.beyond-first-order-algebra-all-orders` (targeted
  read; the file is 5.4 MB and was not scanned in full).
- `scripts/payload_kit.py` L60-104, L116-170, L328-424, L490-517 (to_crlf_payload,
  guards, compile_cert, main) and L63-66; `scripts/label_index.py ass:dictionary`,
  `def:rhoD`, `sec:ch17-done` (all three confirmed defined and used).

Corpus records relied on (all re-confirmed live or in the 343/344/325/326 integrated
text): the symbol formula and transport/boundary recursions (344); the second-order
momenta/density/centre and the flux/bulk records (343, appH L3657, L3716, L3742,
L3853-3858, L3892-3912, L3943-4014); the first-order nonconstant-background five-
ingredient construction (325/326). No citation is imported from the untrusted imported
draft; `verify_A_cut.py` was never run.

## Research and reasoning

All objects are formal power series in \(\epsilon\) with polynomial coefficients in
the \(d\) coordinates \(y^\mu\), over the constant antisymmetric \(\theta_0\) of the
Darboux class. The Moyal product is \(f\star g=\sum_n \frac{(\mathrm i/2)^n}{n!}
\theta_0^{\alpha_1\beta_1}\cdots\theta_0^{\alpha_n\beta_n}
(\partial_{\alpha_1\cdots\alpha_n}f)(\partial_{\beta_1\cdots\beta_n}g)\), finite on
polynomial symbols; the derivation is \(\mathcal Dg=\mathrm i[g,G]_\star\). The
notation, the symbol formula \(s_n=\mathcal D^{n-1}(n\theta_0A-w)/n!\), the transport
recursion \(V_m=(m+1)s_{m+1}-\sum_{k=1}^m(D_ys_k)V_{m-k}\), the boundary recursion
\(Z_1=-fV_\epsilon\), \(Z_{k+1}=\partial_\epsilon Z_k-(\operatorname{div}Z_k)V_\epsilon\)
and the extraction \([\epsilon^k]I=(1/k!)\oint Z_k(0)\cdot n\,d\sigma\) are the 344
records, re-used unchanged.

**(A) Symbol anchors.** \([y^\mu,G]_\star=\mathrm iw^\mu\) (A1); \(s_1=\theta_0b=v_1\)
(A2); \(s_2=h=\mathrm i\theta_0[A,G]_\star-\tfrac{\mathrm i}{2}[w,G]_\star\) (A3, corpus
L3716). A4 verifies the 344 closed form against the **direct** conjugation
\(\sigma=E^{-1}\star X\star E\) computed as a star series to \(\epsilon^3\) with
\(E=\exp_\star(\mathrm i\epsilon G)\) and \(E^{-1}\) built from the defining relation
\(E^{-1}\star E=1\): \(s_1,s_2,s_3\) agree coefficient-wise on both 2D witnesses.
*This session found and fixed a sign bug in the recursive star-inverse* (it added the
correction sum \(\sum_{j<k}E^{-1}_j\star E_{k-j}\) instead of subtracting it); with the
corrected recursion \(E^{-1}_k=-E_k-\sum_{j<k}E^{-1}_j\star E_{k-j}\) the two routes
agree, and the exact inverse \(E^{-1}_k=(-1)^kE_k=\exp_\star(-\mathrm i\epsilon G)\)
coefficients (BCH terminates since \([\mathrm i\epsilon G,-\mathrm i\epsilon G]_\star=0\))
gives the same \(\sigma\). The bug lived only in this verification pack and was never
in the manuscript.

**(B) Dressed slice and graph height.** With \(\Pi=\{y^s=0\}\), \(z=(y^\alpha)_{\alpha\ne s}\),
the slice \(\{\sigma^s=0\}\) is a graph \(y^s=\Gamma_\epsilon(z)=\sum_{n\ge1}\epsilon^nH_n(z)\)
with \(H_n=-[\epsilon^n]\sum_{k=1}^n\epsilon^ks_k^s(z,\Gamma_{n-1})\). This reproduces
the recorded \(H_1=-g|_\Pi\), \(H_2=(g\,\partial_sg-h^s)|_\Pi\) (corpus L3742) on all
five witnesses; the reparametrisation term \(g\,\partial_sg|_\Pi\) is exactly what the
naive \(H_2=-h^s|_\Pi\) misses (tooth B4t). The first undetermined order is
\(\rho_{K+1}=[\epsilon^{K+1}]\sigma_\epsilon(\Gamma_K)\ne0\) (B2s; \(\rho_4=3y_0^8+25y_0^6-21y_0^2/2\)
for W2C). A **two-scale numerical oracle** (B2a/B2b) confirms a true root \(t^\ast\) of
the truncated symbol near \(\Gamma_3\) with \(|t^\ast-\Gamma_3|=O(\epsilon^4)\)
(ratio 15.6 at \(\epsilon=0.08/0.04\)) and sharp residual
\((t^\ast-\Gamma_3)\partial_t\sigma|_{\Gamma_3}+\epsilon^4\rho_4=O(\epsilon^5)\)
(ratio 32.0 at \(\epsilon=0.01/0.005\)). The two scales are needed because at the coarse
\(\epsilon\) the \(\epsilon^6\) term is not yet negligible; this design choice is recorded
in Decisions Taken.

**(C) Inverse map, two routes plus transport-composition.** \(\sigma_\epsilon\circ
G_\epsilon=\mathrm{id}\), \(G_\epsilon=y+\sum_{n\ge1}\epsilon^nu_n\), gives
\(u_n=-s_n-\sum_{k=1}^{n-1}[\epsilon^{n-k}]s_k(G_\epsilon)\) (substitution route,
reproducing \(u_1=-v_1\), \(u_2=(v_1\cdot\nabla)v_1-s_2\), corpus 342 L3853-3858; C1).
An independent single-pass `xreplace` residual confirms \(\sigma_\epsilon(G_\epsilon)-z
=O(\epsilon^{K+1})\) (C2). Differentiating the identity gives the transport form
\(\partial_\epsilon G_\epsilon=-V_\epsilon\circ G_\epsilon\) -- **the composition, not the
pointwise product with \(\partial_\epsilon G_\epsilon\)** -- hence
\(n\,u_n=-[\epsilon^{n-1}](V_\epsilon\circ G_\epsilon)\) (C3), with explicit
\(2u_2=-V_1-(\partial v_1)u_1\) and
\(3u_3=-V_2-(\partial V_1)u_1-\tfrac12(\operatorname{Hess}V_0)(u_1,u_1)-(\partial V_0)u_2\)
(C3x). *The composition form was corrected earlier this work*: the pointwise-product
reading \(n u_n=-[\epsilon^{n-1}]V_\epsilon G_\epsilon\) is false; the chain rule on
\(\sigma_\epsilon\circ G_\epsilon=\mathrm{id}\) produces \(V_\epsilon\circ G_\epsilon\).

**(D) H-u reparametrisation.** The same dressed slice admits
\(\Gamma_\epsilon(z)=u_\epsilon^s(\zeta(z),0)\) with the \(s\)-slot pinned to \(0\) and
\(\zeta^\alpha=y^\alpha+\sum_{k\ge1}\epsilon^ks_k^\alpha(y,\Gamma_\epsilon(y))\) for
\(\alpha\ne s\); coefficient-wise
\(H_n=\sum_{m=1}^n[\epsilon^{n-m}]u_m^s(\zeta,0)\) (D2), a **p-shifted sum** (the naive
\(m=n\)-only version fails). Second order:
\(H_2=u_2^s|_\Pi+\sum_{\alpha\ne s}(\partial_\alpha u_1^s)|_\Pi v_1^\alpha|_\Pi\) (D1).
The \(s\)-slot pinning is essential: contracting over all \(\alpha\) adds the spurious
\((\partial_su_1^s)|_\Pi v_1^s|_\Pi\) (tooth D3t).

**(E) Induced density and Jacobian.** \(\rho_\epsilon=(1+|\nabla\Gamma_\epsilon|^2)^{1/2}
=1+\tfrac{\epsilon^2}{2}|\nabla H_1|^2+\epsilon^3\nabla H_1\cdot\nabla H_2+O(\epsilon^4)\)
(starts at \(\epsilon^2\); E1, against a direct sqrt series; tooth E2t: \(\rho_1=0\)
structurally, \(\rho_2\ne0\) iff \(H_1\not\equiv0\)). \(J_\epsilon=\det\nabla G_\epsilon
=1-\epsilon\operatorname{div}v_1+O(\epsilon^2)\) with \(j_1=-\operatorname{div}v_1
=-\tfrac12\theta_0F\), \(F=dA\) (F1, corpus L3907/L3657). Two independent routes for
\(J_\epsilon\): the Leibniz determinant series and \(\exp(\operatorname{tr}\log(\mathrm{id}+N))\)
agree to order \(K\) (F2). Teeth F3t: the corpus sign \(j_1=-\operatorname{div}v_1\) is
pinned (\(+\operatorname{div}v_1\) differs) and the off-diagonal determinant terms are
real (the diagonal-only product differs).

**(F) Flux, divergence-free, bulk.** \(X_\epsilon^{\mu\beta}=\theta_0^{\alpha\beta}
\partial_\alpha\sigma^\mu\) has coefficients \(\theta_0^{\alpha\beta}\partial_\alpha s_n^\mu\)
that reproduce the 343 boundary-flux expansion at \(n=0,1,2\) (with \(v_1,h\) from the
star data, not from \(s_1,s_2\)) and give the \(n=3\) coefficient (G1, new data on SYN).
\(\operatorname{div}X_\epsilon^\mu=\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta
\sigma^\mu=0\) coefficient-wise (G2, antisymmetric against symmetric Hessian). The
density-weighted adjoint bulk term \(B^\mu=-\mathrm iX_\epsilon^{\mu\beta}\partial_\beta
\log\rho\): against \(J_\epsilon\), \(B_1=\mathrm i\epsilon\theta_0^{\mu\beta}
\partial_\beta(\operatorname{div}v_1)=\tfrac{\mathrm i\epsilon}{2}\theta_0^{\mu\beta}
\partial_\beta(\theta_0F)\) (corpus L3908) and an explicit \(B_2\); against the graph
density \(B_1=0\), \(B_2=-\tfrac{\mathrm i}{2}\theta_0^{\mu\beta}\partial_\beta
|\nabla H_1|^2\); against the flat density \(B\equiv0\) (G4b-J, G4b-graph, G6). The
product rule \(\sum_\beta\rho\,\partial_\beta X^{\mu\beta}=X^{\mu\beta}\partial_\beta\rho\)
holds coefficient-wise (G3, equivalent to \(\operatorname{div}X_\epsilon=0\), the
bulk-term mechanism). Tooth G4t: \(B_1(J)\ne0\) somewhere, so the bulk term is real data.

**(H) State-cut part and the fixed-density tooth.** For polynomial test densities over
the disc and the square, the direct pullback \(\int_R(\mu\circ G_\epsilon)J_\epsilon\,dy\)
agrees with the 344 boundary recursion \((1/k!)\oint Z_k(0)\cdot n\,d\sigma\) at every
\(k=1,2,3\) reached (H1; three densities \(\times\) two regions \(\times\) three
witnesses, exact region integrals cross-checked against scipy in S0a-S0d). Both sides
are linear in the density, so the identity holds for every linear combination of the
checked densities. For \(f_\epsilon=f_0+\epsilon f_1\) the fixed-density recursion is
exact at order \(\epsilon^2\) only up to the dropped boundary term:
\([\epsilon^2]I(f_0+\epsilon f_1)=\tfrac1{2!}\oint Z_2(0,f_0)\cdot n\,d\sigma
-\oint f_1(v_1\cdot n)\,d\sigma\) (H2), which quantifies the 344 honest negative that
the extraction requires \(\partial_\epsilon f=0\). *This session found and fixed a bug
in the H2 pack*: `compose_series` places each monomial coefficient in the \(\epsilon^0\)
slot, so feeding it the \(\epsilon\)-dependent input \(f_0+\epsilon f_1\) shifted the
order by one; H2 now composes \(f_0\) and \(f_1\) separately and recombines with an
order shift \(fEser[k]=f_{0}ser[k]+f_{1}ser[k-1]\), which is the faithful
\((f_0+\epsilon f_1)\circ G_\epsilon=f_0\circ G_\epsilon+\epsilon(f_1\circ G_\epsilon)\).
Only H2 fed an \(\epsilon\)-dependent input; every other `compose_series` call site uses
an \(\epsilon\)-independent density, and the precondition is now documented in the
helper docstring.

**Comparison with the original target.** The original target (a derivation of
`ass:dictionary`, or a re-derivation of the other critical-path chains without it) is
**not** addressed: this package supplies the beyond-first-order ingredient recursions
and their verification inside the constant-\(\theta_0\) Darboux class. It is
derivation-grade input to sub-problem 1 (the slice, momenta and state-cut data the
nonconstant-background construction would consume beyond first order), not a step of
it, and it closes nothing.

## Claim classification

- **Established (exact formal identities, verified symbolically to the computed order;
  the recursions generate all orders):** the symbol anchors A1-A4; the graph-height
  recursion and its corpus match B1; the inverse-map recursions C1-C3 and the explicit
  C3x; the H-u reparametrisation D1-D2; the density expansion E1; the Jacobian and its
  two routes F1-F2; the flux reproduction, \(\operatorname{div}X_\epsilon=0\) and the
  product rule G1-G3; the bulk terms G4b-J/G4b-graph/G6; the state-cut extraction
  identity H1; the fixed-density tooth H2. Each is an identity of formal power series
  with polynomial coefficients; "verified" means checked coefficient-wise on the
  witnesses at the reached order.
- **Conditional / numerical:** the two-scale oracle B2a/B2b (a true root of the
  truncated symbol exists near \(\Gamma_K\) with the stated \(O(\epsilon^{K+1})\),
  \(O(\epsilon^{K+2})\) scalings, at the test point \(y_0=2/5\) and the stated
  \(\epsilon\) pairs; this is a numerical scaling check, not an existence theorem);
  the first-undetermined-order coefficient \(\rho_{K+1}\ne0\) B2s (symbolic, but the
  non-vanishing is at the computed orders).
- **Formal / not established as operator data:** the order-\(\epsilon^3\)-and-beyond
  symbols, the inverse map, the density, the Jacobian, the flux and the bulk term exist
  only as formal coefficients; no existence, convergence or self-adjointness is proved.
- **Phenomenological input / fit:** none. **Conjecture / mechanism:** none.
- **Unresolved step (named, not addressed):** the state of the Gaussian action about
  \(X\) (the kernel \(Q_X\)); the electric centre and any gauge-invariant subalgebra;
  the Presentation-A algebra on nonconstant backgrounds beyond the first order of the
  325/326 records; the identification sub-problem (sub-problem 2); `ass:dictionary`;
  the general matrix-to-modular map.

## Proposed changes

One insertion, one file (`chapters/appH-microscopic-proofs.tex`). No deletions, no
replacements, no `bib/` change, no label change, no status change. The paragraph is
addeditive: it records the beyond-first-order ingredient recursions established and
verified in this package, inside the constant-\(\theta_0\) Darboux class, with an
explicit boundedness sentence.

### `chapters/appH-microscopic-proofs.tex` (single insertion)

**Anchor (quoted, confirmed unique by search and by the generator's uniqueness
assert; PRE line 4028, preceded by a blank line):**

```latex
\paragraph{Missing step.}
Either route of the Problem~A item of Section~\ref{sec:ch17-done}:
```

The four other `\paragraph{Missing step.}` occurrences (lines 4089, 7708, 7741 and
later) have different following lines; the two-line anchor above occurs exactly once.

**Insertion point.** Immediately before the anchor, i.e. directly after the 344
paragraph, which ends (lines 4024-4026, kept verbatim):

```latex
This every-order formal continuation leaves
Problem~A OPEN, CRITICAL PATH for the matrix-derived label, and its completion
PROGRAMME CONDITIONAL.
```

followed by one blank line (line 4027, kept). The payload is one contiguous paragraph
block ending with its own single status line; it does not split or modify any existing
sentence.

**Payload (exact integrated text; CRLF, UTF-8 no BOM, ASCII, 6,583 B, 124 CRLF lines,
sha1 `f81e4002fee2e65754ad0af195210f28be06fa9f`; byte-identical to
`payload_src_345_r1.tex` in this folder):**

```latex
\paragraph{The dressed slice, momenta, density, flux and cut extraction at every
perturbative order (formal continuation; bounded).}
The dressed symbol and the dressed cut are recorded at every perturbative order in
the paragraph on the dressed symbol and the dressed cut, within the
constant-\(\theta_0\) Darboux class. This paragraph continues the Presentation-A
ingredients of that class beyond first order: the dressed slice and its graph
height, the inverse map, the induced one-particle density and the inverse-map
Jacobian, the boundary flux and the density-weighted adjoint bulk terms, and the
state-cut part of the extraction. Keep the notation of that paragraph:
\(X^\mu=x^\mu+\epsilon\theta_0^{\mu\alpha}A_\alpha\),
\(E=\exp_\star(\mathrm i\epsilon G)\),
\(\sigma^\mu=y^\mu+\sum_{n\ge1}\epsilon^ns_n^\mu\), \(v_1=\theta_0b\),
\(w^\mu=(\theta_0\partial G)^\mu\), \(V_\epsilon=\sum_{m\ge0}\epsilon^mV_m\),
\(Z_1=-fV_\epsilon\),
\(Z_{k+1}=\partial_\epsilon Z_k-(\operatorname{div}Z_k)V_\epsilon\), and
\([\epsilon^k]I=(1/k!)\int_{\partial R}Z_k(0)\cdot n\,d\sigma\). Every object
below is a formal power series in \(\epsilon\) with polynomial coefficients; no
existence, convergence or self-adjointness is established.

Fix a slice coordinate \(s\), write \(\Pi=\{y^s=0\}\) and
\(z=(y^\alpha)_{\alpha\ne s}\), and put \(g=v_1^s|_\Pi\), \(h=s_2^s|_\Pi\). The
dressed slice \(\{\sigma^s=0\}\) is a graph
\(y^s=\Gamma_\epsilon(z)=\sum_{n\ge1}\epsilon^nH_n(z)\) with
\[
  H_n(z)=-\bigl[\epsilon^n\bigr]\sum_{k=1}^{n}\epsilon^k
  s_k^s\bigl(z,\Gamma_{n-1}(z)\bigr).
\]
This reproduces the recorded \(H_1=-g|_\Pi\) and \(H_2=(g\,\partial_sg-h^s)|_\Pi\);
the reparametrisation term \(g\,\partial_sg|_\Pi\) is exactly what the naive
\(H_2=-h^s|_\Pi\) misses. At order \(K\) the truncated symbol vanishes to order
\(K\), \(\sigma_\epsilon(\Gamma_K)=0\bmod\epsilon^K\), with first undetermined
coefficient \(\rho_{K+1}=[\epsilon^{K+1}]\sigma_\epsilon(\Gamma_K)\ne0\). A
two-scale numerical oracle confirms a true root \(t^\ast\) of the truncated
symbol near \(\Gamma_K\) with
\[
  |t^\ast-\Gamma_K|=O(\epsilon^{K+1}),\qquad
  (t^\ast-\Gamma_K)\,\partial_t\sigma_\epsilon|_{\Gamma_K}
  +\epsilon^{K+1}\rho_{K+1}=O(\epsilon^{K+2}).
\]

The inverse map \(\sigma_\epsilon\circ G_\epsilon=\mathrm{id}\),
\(G_\epsilon=y+\sum_{n\ge1}\epsilon^n u_n\), gives
\[
  u_n=-s_n-\sum_{k=1}^{n-1}\bigl[\epsilon^{n-k}\bigr]s_k(G_\epsilon),
\]
reproducing \(u_1=-v_1\) and \(u_2=(v_1\cdot\nabla)v_1-s_2\). Differentiating the
identity gives the transport form
\(\partial_\epsilon G_\epsilon=-V_\epsilon\circ G_\epsilon\), the composition and
not the pointwise product with \(\partial_\epsilon G_\epsilon\), hence
\[
  n\,u_n=-\bigl[\epsilon^{n-1}\bigr]\bigl(V_\epsilon\circ G_\epsilon\bigr),
\]
with the explicit second and third orders
\[
  2u_2=-V_1-(\partial v_1)\,u_1,\qquad
  3u_3=-V_2-(\partial V_1)\,u_1-\tfrac12(\operatorname{Hess}V_0)(u_1,u_1)
  -(\partial V_0)\,u_2 .
\]
The same dressed slice admits the graph parametrisation
\(\Gamma_\epsilon(z)=u_\epsilon^s(\zeta(z),0)\), where the \(s\)-slot is pinned to
\(0\) and \(\zeta^\alpha=y^\alpha+\sum_{k\ge1}\epsilon^ks_k^\alpha(y,\Gamma_\epsilon(y))\)
for \(\alpha\ne s\); coefficient-wise
\[
  H_n=\sum_{m=1}^{n}\bigl[\epsilon^{n-m}\bigr]u_m^s(\zeta,0),
\]
whose second order is
\[
  H_2=u_2^s|_\Pi+\sum_{\alpha\ne s}(\partial_\alpha u_1^s)|_\Pi\,v_1^\alpha|_\Pi .
\]
Contracting over all \(\alpha\) instead of \(\alpha\ne s\) adds the spurious term
\((\partial_su_1^s)|_\Pi\,v_1^s|_\Pi\).

The induced one-particle density
\(\rho_\epsilon=(1+|\nabla\Gamma_\epsilon|^2)^{1/2}\) starts at order
\(\epsilon^2\),
\[
  \rho_\epsilon=1+\tfrac{\epsilon^2}{2}|\nabla H_1|^2
  +\epsilon^3\,\nabla H_1\cdot\nabla H_2+O(\epsilon^4),
\]
and the inverse-map Jacobian \(J_\epsilon=\det\nabla G_\epsilon\) obeys
\(J_\epsilon=1-\epsilon\operatorname{div}v_1+O(\epsilon^2)\) with
\(j_1=-\operatorname{div}v_1=-\tfrac12\theta_0F\), \(F=dA\). The boundary flux
\(X_\epsilon^{\mu\beta}=\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu\) has
coefficients \(\theta_0^{\alpha\beta}\partial_\alpha s_n^\mu\) that reproduce the
recorded expansion at \(n=0,1,2\) and give the \(n=3\) coefficient; and
\(\operatorname{div}X_\epsilon^\mu=0\) holds coefficient-wise, being the
antisymmetric \(\theta_0\) contracted against the symmetric Hessian of
\(\sigma^\mu\). The
density-weighted adjoint bulk term
\(B^\mu=-\mathrm iX_\epsilon^{\mu\beta}\partial_\beta\log\rho\) against
\(J_\epsilon\) gives
\[
  B_1=\mathrm i\epsilon\,\theta_0^{\mu\beta}\partial_\beta(\operatorname{div}v_1)
  =\tfrac{\mathrm i\epsilon}{2}\theta_0^{\mu\beta}\partial_\beta(\theta_0F),
\]
and against the graph density \(B_1=0\) and
\(B_2=-\tfrac{\mathrm i}{2}\theta_0^{\mu\beta}\partial_\beta|\nabla H_1|^2\);
against the flat density \(B\equiv0\).

Finally the state-cut part of the extraction. For polynomial test densities over
the disc and the square, the direct pullback \(\int_R(\mu\circ G_\epsilon)J_\epsilon\,dy\)
agrees with the boundary recursion \((1/k!)\int_{\partial R}Z_k(0)\cdot n\,d\sigma\)
at every order \(k=1,2,3\) reached; both sides are linear in the density, so the
identity holds for every linear combination of the checked densities. For a
background-dependent density \(f_\epsilon=f_0+\epsilon f_1\) the fixed-density
recursion is exact at order \(\epsilon^2\) only up to the boundary term it drops:
\[
  [\epsilon^2]I(f_0+\epsilon f_1)=\frac{1}{2!}\int_{\partial R}Z_2(0,f_0)\cdot n\,d\sigma
  -\int_{\partial R}f_1\,(v_1\cdot n)\,d\sigma ,
\]
which quantifies the recorded honest negative that the extraction requires
\(\partial_\epsilon f=0\).

These are formal statements about the symbol of the dressed coordinate matrices and
the spectral cut \(1_{\sigma^{-1}(R)}(J^Y)\) of the commuting tuple \(J^Y\). They
do not extend the cut of the bare noncommuting coordinates \(X\), they do not
construct the state of the Gaussian action about \(X\), they do not extend the
electric centre beyond first order, they do not construct the Presentation-A algebra on nonconstant
backgrounds, and they do not address the identification sub-problem. The
order-\(\epsilon^3\) symbol is given only as a formal coefficient whose actual
existence is not established; Assumption~\ref{ass:dictionary} is not derived. This
beyond-first-order data paragraph leaves Problem~A OPEN, CRITICAL PATH for the
matrix-derived label, and its completion PROGRAMME CONDITIONAL.
```

**Byte accounting (from `output_make_payload_345_r1.txt`, reproduced exactly):**

| quantity | value |
|---|---|
| PRE (`chapters/appH-microscopic-proofs.tex` as pinned) | sha1 `30f44f5f148ff222ca9ffe6156f280194557d798`, 1,847,715 B |
| INS (payload) | sha1 `f81e4002fee2e65754ad0af195210f28be06fa9f`, 6,583 B, CRLF=124 |
| POST (spliced, written to `appH-spliced-345-r1.tex`) | sha1 `3254a1a4e25bb9b0fe9a03922bc2403126744d1b`, 1,854,298 B |
| POST \(-\) INS | 6,583 B \(=\) INS exactly (canonical splice: anchor kept, payload inserted before it) |
| anchor line | PRE 4028 -> POST 4152; payload occupies POST lines 4028-4151 |

The PRE pin equals the tree state at integration ordinal 241 (the 344 integration), as
recorded in `review-r2.md` of 344. If any further integration moves `appH` before this
payload is spliced, the generator's pin assert will fail and the pin must be re-taken
against the current tree before re-running the generator (this is the integrator's
step, not mine).

**What is kept.** Everything in `chapters/appH-microscopic-proofs.tex` outside the
insertion: the 344 paragraph above (including its boundedness sentence "the momenta,
the state and the centre are not extended beyond first order", which remains true of
that paragraph and is not contradicted -- the new paragraph extends the *formal*
momenta-type ingredients and the state-cut part of the extraction beyond first order,
while its own boundedness sentence keeps the state, the centre, the algebra and the
identification sub-problem visibly not done), the `Missing step.` paragraph below, and
every other section. No equation is removed or replaced.

**Stale passages elsewhere.** None identified. The new paragraph refers to "the
paragraph on the dressed symbol and the dressed cut" (the 344 paragraph directly above)
and re-uses its notation verbatim; no other passage claims these ingredients are or
are not available beyond first order, so no replacement text is needed. If the
integrator finds a conflicting passage, the smallest edit is a one-clause pointer in
that passage to the new paragraph, subject to a separate round.

**Refs and labels.** The only `\ref` added is `ass:dictionary` (exists; verified by
`python scripts/label_index.py ass:dictionary` before writing the payload). No new
labels are introduced, so no duplicate-label risk. One status line closes the block.

## Verification scripts

All scripts are self-contained, independent implementations (the verify pack does not
import the 344 scripts; it re-derives every corpus value from the recorded equations in
`chapters/appH-microscopic-proofs.tex` and cross-checks). Run from the repository root
with `python -I`. Persisted outputs are in this folder.

1. **`verify_345_r1.py`** (59,816 B) -- 149 checks: A1-A4 symbol anchors (including
   the direct star conjugation with the corrected recursive star-inverse), B1-B4t
   graph height, first-undetermined order and the two-scale numerical oracle, C1-C3x
   inverse map (substitution route, single-pass residual, transport-composition form,
   explicit orders 2 and 3), D1-D3t H-u reparametrisation (p-shifted sum, \(s\)-slot
   pinning, spurious-term tooth), E1-E2t induced density, F1-F3t Jacobian (two routes,
   corpus sign pin, off-diagonal tooth), G1-G6 flux, div-free, product rule, bulk terms
   (three density choices) and the \(B_1(J)\ne0\) tooth, H1-H2 state-cut extraction
   (three densities x two regions x three witnesses, exact region integrals
   cross-checked against scipy at S0a-S0d; fixed-density tooth). Every guard and every
   "differs" tooth has an injected positive control.
   - command: `python -I proposals/345-momenta-state-centre-beyond-first-order/verify_345_r1.py`
   - expected: `SUMMARY: ALL CHECKS PASS (149 checks)` and exit code 0; zero `FAIL`
     lines. Persisted: `output_verify_345_r1.txt` (the `EXIT=` line is the
     authoritative code; the shell wrapper's own exit is 0 regardless).
   - invariant lines to grep (witness "2D-C cubic" unless noted):
     `H1=y0**3, H2=1/2 - 5*y0**4`; `H_3=15*y0**5 - 11*y0/2`;
     `rho_4=3*y0**8 + 25*y0**6 - 21*y0**2/2`; B2a `ratio 15.6` (window 8-32),
     `diff(0.08)=6.16e-05 diff(0.04)=3.94e-06`; B2b `ratio 32.0` (window 20-60),
     `sharp(0.01)=3.06e-11 sharp(0.005)=9.56e-13`; `div v_1=y1**2` and
     `(1/2)theta_0F=y1**2`.

2. **`make_payload_345_r1.py`** (3,521 B) -- payload generator: kit self-test with 23
   positive controls, PRE pin assert (sha1 + length + anchor uniqueness + blank-line
   guard), `to_crlf_payload`, backslash escape-survival guard, `check_payload` with
   `GuardConfig(start=b"\\paragraph{", closer=b"PROGRAMME CONDITIONAL.\r\n\r\n",
   closer_token=b"beyond-first-order data paragraph leaves", ascii_only=True,
   max_inline=90)` and 22 injected controls, canonical `splice_before`, splice report.
   - command: `python -I proposals/345-momenta-state-centre-beyond-first-order/make_payload_345_r1.py`
   - expected: `SELFTEST PASS (23 positive controls fired...)`, `PRE sha1
     30f44f5f148ff222ca9ffe6156f280194557d798  1847715 B  -- pin OK`,
     `anchor unique; PRE line 4028; preceded by blank line`,
     `escape-survival: OK`, `payload guards: CLEAN`, 22 `CTRL-FIRED` lines,
     `GENERATE OK`; writes `appH-spliced-345-r1.tex` (1,854,298 B). Persisted:
     `output_make_payload_345_r1.txt`.

3. **Compile certificate (out-of-repo).** The spliced file must compile as the whole
   manuscript before acceptance. Scratch directory must be outside the repository and
   is removed by the tool.
   - command (fresh scratch path; the one used previously was removed after the run):
     `python scripts/payload_kit.py cert "$TMP/cert345r1" chapters/appH-microscopic-proofs.tex=proposals/345-momenta-state-centre-beyond-first-order/appH-spliced-345-r1.tex --probe "density, flux and cut extraction" --probe "the composition and not the pointwise product" --probe "quantifies the recorded honest negative" --probe "nonconstant backgrounds"`
   - expected: `CERT PASS`, `EXIT=0`, `rc=[0, 0, 0, 0]`, undefined citations/references
     0, multiply defined 0, Overfull hbox total 1 / \(>2\)pt 0 / max 0.245pt,
     `724 pages`, the three new-text probes =1 each (`nonconstant backgrounds` =40 is
     the pre-existing corpus count plus the new use), `git diff --check rc=0`,
     trailing-space control `FIRED`, `scratch trees removed: True`. Persisted:
     `output_cert_345_r1.txt` (run against the payload as generated; re-run only if
     the payload changes).

4. **Label index.** `python scripts/label_index.py ass:dictionary` was run before the
   payload was written; `ass:dictionary` is defined once and the new `\ref` is to that
   existing label only.

## Decisions Taken

1. **Target route.** Took avenue 1 of the 344 review-r2 ranked list (momenta/state/centre
   ingredients beyond first order) as the target, per the derivation-first dispatch
   priority: these recursions are the formal ingredient data that the sub-problem-1
   missing-step derivation consumes beyond first order. Rejected: extending the 344
   no-go to a wider class (negative-first, deprioritized); the identification
   sub-problem (depends on sub-problem 1 and on the state/centre, neither available).
2. **Boundedness wording.** Kept "they do not construct the Presentation-A algebra on
   nonconstant backgrounds" (the manuscript's own route-(b) term, appH L4039) rather
   than "general non-Darboux backgrounds". The first generator run used the latter and
   the certificate was invalidated and re-run; the wording was then frozen. Rejected:
   further churn on the boundedness clause.
3. **Two-scale oracle.** Coarse pair \(\epsilon=0.08/0.04\) for the root displacement
   \(|t^\ast-\Gamma_3|=O(\epsilon^4)\) (ratio window 8-32, observed 15.6); fine pair
   \(\epsilon=0.01/0.005\) for the sharp residual (ratio window 20-60, observed 32.0).
   Rejected: a single coarse pair -- at \(\epsilon=0.08\) the \(\epsilon^6\) remainder
   is not yet negligible against the \(\epsilon^4\) term, and the coarse pair alone
   would misreport the residual order.
4. **Star-inverse fix over substitution.** Kept the recursive star-inverse
   \(E^{-1}_k=-E_k-\sum_{j<k}E^{-1}_j\star E_{k-j}\) (corrected this session: the
   correction sum is subtracted, from \(E^{-1}\star E=1\)) as the independent check in
   A4, rather than substituting the closed BCH form \(E^{-1}_k=(-1)^kE_k\); both routes
   now agree and the closed form is recorded as a cross-check. Rejected: deleting the
   direct-conjugation check (it is the only place the 344 symbol formula is tested
   against the definition of \(\sigma\)).
5. **H2 composition split.** Fixed the fixed-density tooth by composing \(f_0\) and
   \(f_1\) separately through `compose_series` and recombining with the order shift
   \(fEser[k]=f_0ser[k]+f_1ser[k-1]\), plus documenting the \(\epsilon\)-independence
   precondition in the helper docstring. Rejected: loosening `compose_series` to accept
   \(\epsilon\)-dependent inputs (every other call site passes \(\epsilon\)-independent
   densities; a looser helper would hide the same bug at future call sites).
6. **D1 printed-name typo left as is.** The D1 check's printed NAME string carries a
   sign typo ("-" where the code computes the correct "+"); the assertion itself is the
   correct identity \(H_2=u_2^s|_\Pi+\sum_{\alpha\ne s}(\partial_\alpha u_1^s)|_\Pi
   v_1^\alpha|_\Pi\) and passes. Editing the string now would desynchronise the
   persisted `output_verify_345_r1.txt` from the script; disclosed to the gatekeeper
   instead. Rejected: an in-place string edit plus a full re-run for cosmetics.
7. **Independent re-derivation.** The verify pack re-derives the corpus values
   (\(H_1,H_2,u_1,u_2,j_1,B_1\), the flux expansion at \(n=0,1,2\)) from the recorded
   equations rather than importing 344's computed numbers, so agreement is a real
   cross-check, not circularity.
8. **Untrusted imported draft.** `reports/imported-draft-every-order-cut-20261231.md`
   was not run and its scripts (including `verify_A_cut.py`) were never executed, per
   dispatch; it is not cited as evidence anywhere in the payload.
9. **Insertion point.** Before the `Missing step.` paragraph (directly after the 344
   paragraph), which is the natural continuation point in the Problem A ledger flow.
   Rejected: appending at the end of the Problem A section (separates the ingredients
   from the paragraph they continue) and splitting the payload into two insertions
   (violates the one-contiguous-block convention).
10. **Check count.** The persisted run reports 149 checks; the count quoted in the
    Result and in this proposal is taken from that run, not from an earlier draft.

## Milestone assessment

Routine. No `MILESTONE.md` trigger applies: the package establishes formal
ingredient recursions inside the constant-\(\theta_0\) Darboux class with an explicit
boundedness sentence; it derives no critical-path target, closes no missing step,
changes no core definition, and touches no status label. It is derivation-grade input
to sub-problem 1 of route (b), not a step of it.

## Status-label recommendation

None. Problem A remains OPEN, CRITICAL PATH for the matrix-derived label, completion
PROGRAMME CONDITIONAL, exactly as the new payload's closing line records. No ledger or
Chapter 17 entry is touched.

## Author decision needed

None.

## Remaining open step

To close the original target (a derivation of `ass:dictionary`, or a re-derivation of
the other critical-path chains without it), the following remain, in dependency order:

1. **The state of the Gaussian action about \(X\)** -- the kernel \(Q_X\) -- is not
   constructed beyond the first-order record; every density and cut statement above is
   about the symbol of the dressed coordinates and the spectral cut of the commuting
   tuple \(J^Y\), not about a state on the algebra.
2. **The electric centre and any gauge-invariant subalgebra** are not extended beyond
   first order.
3. **The Presentation-A algebra of `def:rhoD` on nonconstant backgrounds** is not
   constructed beyond the first order of the 325/326 records; the recursions above are
   the formal ingredient data that construction would consume.
4. **The identification sub-problem (sub-problem 2)** -- the error-controlled
   identification of the constructed datum with \(H_D\) or \(U_{\mathrm{ent}}\) -- is
   not addressed and depends on 1-3.
5. **`ass:dictionary` itself** -- its derivation from the matrix model with the error
   at each order in \(\Theta\) -- remains the open critical-path target.

## Special instructions for the gatekeeper

- **Scope limits that must not be relaxed.** The paragraph claims only exact formal
  power-series identities inside the constant-\(\theta_0\) Darboux class, at the
  computed orders. It must not be read as constructing the Presentation-A algebra on
  nonconstant backgrounds, constructing the state, extending the centre, addressing the
  identification sub-problem, or deriving `ass:dictionary`. The boundedness sentence and
  the closing status line are part of the payload; if either is edited, the generator
  pin, the guards and the certificate must all be re-run.
- **No existence claims.** The order-\(\epsilon^3\)-and-beyond symbols, the inverse
  map, the density, the Jacobian, the flux and the bulk term are formal coefficients;
  the numerical oracle (B2a/B2b) is a scaling check at one test point, not an existence
  theorem. Do not upgrade any of these in the integrated text.
- **What to re-derive independently.** (i) The D2 identity
  \(H_n=\sum_{m=1}^n[\epsilon^{n-m}]u_m^s(\zeta,0)\) -- the \(p\)-shift is essential and
  the \(m=n\)-only version fails; (ii) the \(s\)-slot pinning in \(\zeta\) (contracting
  over all \(\alpha\) adds the spurious \((\partial_su_1^s)|_\Pi v_1^s|_\Pi\), tooth
  D3t); (iii) the transport form \(\partial_\epsilon G_\epsilon=-V_\epsilon\circ
  G_\epsilon\) -- composition, not pointwise product; (iv) the H2 identity and its
  dropped boundary term \(-\oint f_1(v_1\cdot n)\,d\sigma\); (v) the A4 star-inverse
  sign (the defining relation \(E^{-1}\star E=1\) requires subtracting the correction
  sum).
- **Known defects disclosed.** (a) The D1 check's printed NAME string has a sign typo
  ("-" for "+"); the code and assertion are correct (Decisions Taken 6). (b)
  `compose_series` requires \(\epsilon\)-independent inputs (documented precondition);
  H2 was the only violator and is fixed. (c) The B2 oracle uses \(y_0=2/5\) as the test
  point; the ratios are window-checked, not threshold-tightened.
- **PRE pin freshness.** The generator pins `appH` at sha1
  `30f44f5f148ff222ca9ffe6156f280194557d798` / 1,847,715 B (the tree at ordinal 241).
  The tree is permanently dirty on this branch; re-verify the pin against the live tree
  before splicing (the generator fails loudly if it moved).
- **Consistency with the 344 paragraph.** The 344 paragraph's sentence "the momenta,
  the state and the centre are not extended beyond first order" describes that
  paragraph's own scope; the new paragraph extends the formal momenta-type ingredients
  and the state-cut part of the extraction beyond first order while its boundedness
  sentence keeps the state, the centre, the algebra and the identification visibly not
  done. Check the juxtaposition reads as a continuation, not a contradiction.
- **Reproduction order.** verify -> make_payload -> cert, in that order; the cert is
  valid only for the exact POST sha1 `3254a1a4e25bb9b0fe9a03922bc2403126744d1b`
  produced above. Any payload edit invalidates it.
