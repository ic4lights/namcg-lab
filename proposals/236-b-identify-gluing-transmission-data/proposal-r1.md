# Proposal 236-b-identify-gluing-transmission-data, round 1

## Result

**The NAMCG doubling gluing is identified.** On the replica cover — the flat cone of total angle
\(2\pi n\) in the normal plane, the slice lifted to the \(2n\) rays \(\chi_j=j\pi\) — the doubling
gluing produces, at every ray, the **regular / continuity transmission data**
\(\tau=1,\ \sigma=0\) for the field, together with (i) the **cyclic monodromy** carried by the
sector condition and, in the Dirac sector, the recorded monodromy \((-1)^{n+1}\) (antiperiodic
polar frame), which the matrix algebra forces, and (ii) the **doubled coefficients entering as a
bounded jumping potential**, not as a point interaction. The data are *determined* by the doubling
construction (the replica path integral is over the form domain; the one-loop operator is the
Friedrichs extension of the doubled-coefficient form, so the normal derivative is completed
continuously), not chosen, and the metric stays emergent.

**Consequence for the item-235 constraint.** The identified data sit at the *non-obstructed* point
of the uniform family: \(\tau=1\) but \(\sigma=0\). The item-235 obstruction (unbounded-below radial
form) requires \(\sigma<0\), so it does **not** apply to the NAMCG gluing. The angular spectrum is
the free cone lattice \(\mu^2=(k/n)^2\ge 0\) and the radial form is bounded below; the negative-mode
census is therefore **not** load-bearing for Problem B. The genuinely NAMCG-specific structure —
the cyclic monodromy and the jumping coefficients — lies **outside** the item-235 \((\tau,\sigma)\)
point-interaction family, so the identification satisfies the item-235 dispatch constraint through
its second branch ("live outside the uniform model class") as well as through \(\sigma=0\).

**This supplies missing input (2) for Problem B; it does NOT close Problem B.** The full
polyhomogeneity/locality proof of Assumption L, the connection sector's index-dependent
transmission data, and the 4D matrix-fibre lift remain open. Problem B stays
**OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL**.

## Target and status

Frontier edge `B.nonblock-h2-identify-gluing-transmission-data`, chain-3 head, rank 9, untried,
positive-aimed. Problem B (`B.nonblock-h2-prove-locality-L-polyhomogeneous`) stays
OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

- Ledger label (appH L2202-2205, `\paragraph{Ledger label.}` under `\section{Problem B: replica Ward identity}`, `\label{sec:status-B}`): **"Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."**
- Original target (appH Missing step, L2225-2234): derive from the microscopic dynamics the entanglement-stationarity condition \(\delta S_D=0\) for the allowed fixed-volume variations, and establish the area contribution and its relation to the *emergent* metric.
- This edge is missing input (2) of the Problem B locality/polyhomogeneity proof, named at appH L2283-2284 ("do not identify which transmission data the NAMCG doubling gluing produces") and as review-r2 avenue 1 / proposal-r3 item 1 of item 235 ("This is the next package").
- Dependencies / gating (ch17 L671-676, read live): "A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is." So a successful identification here is a **conditional / derivation-grade input**, not a closure of B. Chapter 17's Problem B criterion (ch17 L121-137) requires fixed-volume variations of the tensor (non-conformal) block from the microscopic action, a specified map \(g^{(0)}\mapsto g\), and no use of an already-existing metric; none of that is touched here.
- Source hash re-checked this round: `chapters/appH-microscopic-proofs.tex` sha1 `8ca118bbfc619d7108e9ef59fb921ff98df044d9`, 1,357,581 B (matches the pin given in the dispatch; the tree is permanently dirty, so the pin was re-hashed before any anchor-critical read).

**Classification: PROGRAMME-CONDITIONAL** (this edge is a conditional/derivation-grade input to B;
B is DERIVED only after Problem A per ch17 L671-676).

## Source reading

**digest + targeted reads.** `scratch/digest.md` (regenerated after the item-235 integration;
`dirty-chapters: yes`, so the appH pin was re-hashed before anchor-critical reads, per the
make-digest-check-vacuous lesson). Read in full: the Problem B ledger label and Missing step
(appH L2199-2234); the item-235 conditional payload (appH L2236-2287); the replica-cone-coefficient,
contact-term, fermionic-content and fermion-replica-gluing paragraphs (appH L2352-2410); the
replica-built-from-the-matrix-algebra and Dirac-fields-on-it paragraphs (appH L2644-2684); the
modular-flow, rotation-covariant, Dirichlet-to-Neumann and \(P_\ast\)-pairing paragraphs
(appH L2713-2780); the mixed-component, reflection-breaking, Dirac-reflection and
conjugate-half-space paragraphs (appH L2965-3067); ch17 Problem B criterion (L120-137) and the
order/gating list (L645-680); `reports/sme-scout-20261218-0859.md` routes R1-R4, R8, the dated
absence note and the closing note; `reports/graph/frontier.yaml` edge
`B.nonblock-h2-identify-gluing-transmission-data` and the item-235 obstruction summary;
`reports/ledger.md` ## 230-235; item-235 `proposal-r3.md` (headline, model class, remaining-work
items) and `review-r2.md` (ranked avenues, scope). `scripts/label_index.py sec:status-B` run; the
anchor heading `\paragraph{Which first law is established` occurs exactly once (grep count 1).
No file was unreadable.

## Research and reasoning

### 1. What the doubling gluing is, from the recorded structure

The replica construction is recorded explicitly. appH L3016: \(\rho_D\) is "the reduced density
matrix on the wedge \(x^1>0\) of the slice \(x^2=0\) of the state prepared by \(H_-=\{x^2<0\}\),
with the reflection \(P\) of the chart and the matrix index and the fibre identified across the
slice, so that \(\operatorname{Tr}\rho_D^n\) is the integral on the \(n\)-sheeted cover with the
doubled data on every sheet: the coefficients on \(H_-\) and their image under \(P\) on \(H_+\)."
appH L2769: "\(\rho_D\) ... defined with the reflection \(P\) ...: the integral over \(H_-\) glued
to its image under \(P\). Then \(\operatorname{Tr}\rho_D^n\) is the integral on the \(n\)-sheeted
cover with these doubled data on every sheet, and at first order ... the vector index glued without
rotation, the fixed-state replica."

So the gluing has two parts, both *recorded*, neither chosen here:

- **(G1) an identification of the field across the slice by the pairing** \(P\) (bosonic,
  rotation-covariant directions) or \(P_\ast\) (Dirac sector and the \(P_\ast\) connection
  directions), with the fibre glued without rotation;
- **(G2) a doubling of the coefficient fields**: \(c\) on \(H_-\), \(P(c)\) on \(H_+\), i.e. the
  parity decomposition \(c_{++}+c_{+-}+\epsilon\,(c_{-+}+c_{--})\) with \(\epsilon=1\) on \(H_-\),
  \(\epsilon=-1\) on \(H_+\) (appH L3018).

In the normal plane the cover is the flat cone \(C_n\) of angle \(2\pi n\) (appH L2239-2242), the
slice lifts to the \(2n\) rays \(\chi_j=j\pi\) spaced by \(\ell=\pi\), and the symmetries \(P\),
\(R_\pi\) and the inversion \(I\) act on the cover (appH L3018, L3031).

### 2. The identification of the transmission data

**(a) The rays are ordinary points of the cover; the field is a section, not a defect.** The cone
\(C_n\) is a flat manifold away from the apex; the rays \(\chi_j\) are the preimage of the slice and
carry no intrinsic singularity of \(C_n\). The field on the cover is a section, identified across
each ray by (G1). For the scalar sector the pairing acts on the field value at the slice as the
identity (the chart reflection \(x^2\mapsto -x^2\) fixes the value on \(x^2=0\)), so (G1) is
**continuity** \(u(\chi_j^+)=u(\chi_j^-)\).

**(b) The operator is the Friedrichs extension of the doubled-coefficient form.** The one-loop
operator is the Hessian of the Gaussian action on the cover; the replica path integral is over the
form domain. The quadratic form is
\[
  Q[\phi]=\int_{C_n}\bigl(|\mathrm d\phi|_G^2+V_{\mathrm{double}}\,|\phi|^2\bigr),
\]
over \(H^1\) of the cone with the cyclic monodromy, where \(V_{\mathrm{double}}\) is the doubled
coefficient field of (G2). The self-adjoint realization produced by the doubling construction is the
Friedrichs extension of \(Q\). For the **bounded** jumping potential \(V_{\mathrm{double}}\) (the
background coefficients \(F,b\) are smooth away from the apex, appH L2716-2722), the Friedrichs
extension is the operator with \(\phi\) **and** \(\phi'\) continuous across each ray. This is
exactly the recorded domain choice at \(\Sigma\): appH L2394 names "the domain at \(\Sigma\) for
which the longitudinal sector is the image of the regular scalar domain".

**(c) The transmission data are \((\tau,\sigma)=(1,0)\).** In the item-235 dictionary
(appH L2244-2247) the ray condition is
\(u^+=\tau u^-,\ u'^+=\tau^{-1}(u'^-+\sigma u^-)\), i.e. the jump matrix
\(J=\begin{pmatrix}\tau&0\\ \sigma/\tau&\tau^{-1}\end{pmatrix}\in SL(2,\mathbb R)\) (Wronskian
conserved, \(\det J=1\)). Continuity of \(\phi\) and \(\phi'\) across the ray is \(J=\mathbb 1\),
i.e. \(\tau=1,\ \sigma=0\), and this is the **unique** member of the uniform family with
\(J=\mathbb 1\) (verified, script check F1). The jumping coefficients \(V_{\mathrm{double}}\) are a
**potential**, not a point interaction: they do not appear in \(J\).

**(d) The cyclic monodromy is the sector condition; the Dirac monodromy is forced.** The
identification of the field around the apex (\(\chi:0\to 2\pi n\)) is the cyclic monodromy, which in
the item-235 dictionary is the sector condition \(T(\mu)=2\cos(\pi k/n)\) (appH L2260-2263). For the
scalar sector it is trivial (vector index unrotated, appH L2769). For the Dirac sector the recorded
gluings have Cartesian monodromy \((-1)^{n+1}\) (antiperiodic polar frame) or \(+1\) (periodic)
(appH L2404, L3044), and appH L2670 records that "Since \(\Psi\) is a matrix, \(\ell\) is an integer
and **this gluing is not a choice in this replica**": the Dirac monodromy is forced by the matrix
algebra, the same "determined, not chosen" mechanism as the transmission data.

**(e) Consequence: the item-235 obstruction is avoided.** At \((\tau,\sigma)=(1,0)\),
\(T(\mu)=2\cos(\mu\ell)\), the branch equation \(T(\mu)=2\cos(\pi k/n)\) puts every root on the free
cone lattice \(\mu\in\mathbb Z/n\), the transversal roots are exactly the lattice points (script A3;
the tangential roots at the extrema of \(T\) are on the same lattice and are covered by A5), there is
**no attractive root** (\(T(\mathrm i\nu)=2\cosh(\nu\pi)\ge 2\) for \(\nu>0\), script A5), the
angular spectrum is \(\mu^2=(k/n)^2\ge 0\) (script A4), and the radial form is bounded below
(\(\lambda=1/4-\mu^2\le 1/4\), script E1). The item-235 obstruction needs \(\sigma<0\); here
\(\sigma=0\), so it does not apply, and the negative-mode census is not load-bearing for Problem B.

### 3. What is genuinely NAMCG-specific and lies outside the \((\tau,\sigma)\) family

The identification lands at the trivial point \((\tau,\sigma)=(1,0)\) of the uniform family, so the
item-235 *interface-deformed* family with \((\tau,\sigma)\neq(1,0)\) does **not** contain the NAMCG
operator. The NAMCG-specific data are:
- the **cyclic monodromy** (sector condition; Dirac monodromy \((-1)^{n+1}\), forced);
- the **jumping coefficients** \(V_{\mathrm{double}}\) (a bounded potential, whose \(\Sigma\)-jets
  drive the Assumption-L contact terms);
- the **conical delta of the curvature** at the apex (appH L2366), the published source of the
  contact terms, distinct from any interface condition.

This is consistent with the dated absence note of the scout: no published analysis treats an
elliptic/heat/wave problem whose transmission interface passes through a conical/edge stratum or
meets at a singular apex, so a model-class theorem naming the NAMCG domain in this gap would be new.
The DtN warning (scout R8, Arias-Marco et al. arXiv:1609.05142, search-verified) is respected: the
identification specifies the **operator domain** (continuity + Friedrichs), not just DtN data, since
DtN data alone cannot distinguish a cone from a disk.

### 4. Comparison with the original target and with the item-235 model class

The original Problem B target (fixed-volume tensor-block stationarity from the microscopic action)
is untouched. The item-235 model class was a *model* for the jumping-coefficient problem in which
the jump is replaced by uniform transmission data; the identification shows that the NAMCG gluing
does not produce such data (\(\sigma=0\)), so the item-235 family is a toy model whose
\((\tau,\sigma)\neq(1,0)\) members are not the NAMCG operator. The locality proof must therefore be
attacked through the jumping potential and the conical delta, not through interface conditions. This
redirects avenue 5 of review-r2 (the polyhomogeneous expansion) accordingly.

### 5. Literature checked vs not verified

Cited for placement only, at the scout's stated verification levels; no literature result is
imported as a derivation input. `scripts/citecheck.py` run on
`proposals/236-b-identify-gluing-transmission-data/bib-insert-r1.bib`: all six records
**VERIFIED** (BehrndtLangerLotoreichik2013, MantilePosilicanoSini2016,
ClarkGesztesyNicholsZinchenko2012, GilkeyKirstenVassilevich2001, KirstenLoyaPark2005,
Krainer2021 — the last after correcting author to Thomas Krainer and the full title "Extensions of
symmetric operators that are invariant under scaling and applications to indicial operators").
VERIFIED means the record exists and matches, not that the work supports a specific NAMCG claim.
The Krainer scaling-invariant-extension theory (R3) is the published way to *name* the extension at
the apex; Kirsten-Loya-Park (R2) and Vertman are the standing constraint that polyhomogeneity can
fail on cones for general extensions, so the named extension must avoid the pathological regime.
Not independently verified beyond the scout: the Vertman papers, Hintz's cone calculus, Yang, Wang,
Arias-Marco et al. (all search-verified in the scout); the Albeverio-Gesztesy-Høegh-Krohn-Holden
monograph and Kondrat'ev memoir (scout could not verify them; not cited on scout authority).

## Claim classification

| # | claim | class |
|---|-------|-------|
| 1 | The replica cover is the flat cone \(C_n\), slice lifted to \(2n\) rays; the gluing is (G1) pairing-identification + (G2) coefficient doubling (appH L2769, L3016, L3018) | **established** (recorded NAMCG structure) |
| 2 | The rays are ordinary points of \(C_n\); the field is a section identified across each ray by the pairing | **established** (geometry of the branched cover) |
| 3 | The one-loop operator is the Friedrichs extension of the doubled-coefficient form over the form domain | **conditional** (field-theoretic argument; standard in the replica construction, but an assumption about the NAMCG path integral) |
| 4 | The transmission data are \((\tau,\sigma)=(1,0)\), the unique uniform-family point with \(J=\mathbb 1\) | **conditional** (follows from 2+3; script F1 for uniqueness) |
| 5 | The cyclic monodromy is the sector condition; the Dirac monodromy \((-1)^{n+1}\) is forced by the matrix algebra (appH L2670, L2404) | **established** (recorded; script D1, D2) |
| 6 | The doubled coefficients are a bounded jumping potential, not a point interaction | **conditional** (boundedness from the smooth radial block class, appH L2716-2722) |
| 7 | The item-235 \(\tau=1,\sigma<0\) obstruction does not apply; spectrum \((k/n)^2\ge 0\); radial form bounded below | **established given 4** (item-235 classification + script A4, A5, B1, E1) |
| 8 | The NAMCG-specific data (monodromy, jumping potential, conical delta) lie outside the \((\tau,\sigma)\) family | **established** (structural) |
| 9 | The identification supplies missing input (2) but does not close Problem B | **established** (no closure by scope) |
| 10 | The connection sector's index-dependent transmission data; the 4D matrix-fibre lift; the Dirac half of L; the polyhomogeneous expansion | **unresolved** (open steps) |

## Proposed changes

One insert-only conditional paragraph, placed in the Problem B ledger section of
`chapters/appH-microscopic-proofs.tex` immediately after the item-235 payload and immediately
before the heading `\paragraph{Which first law is established (conditional; not closure).}`
(verified unique, grep count 1). It does **not** replace or edit any existing sentence; the
item-235 payload's scope statement ("do not identify which transmission data the NAMCG doubling
gluing produces", appH L2283-2284) stays as it is — it correctly describes what *that* paragraph
does not do, and the new paragraph supplies the identification it names as missing.

**Anchor (quoted boundary).** Insert before the unique line
`\paragraph{Which first law is established (conditional; not closure).}` (appH L2288). The
preceding content is the item-235 payload ending `... fixed-volume stationarity of the tensor block.
Problem~B remains open\r\nand PROGRAMME CONDITIONAL.\r\n\r\n` (appH L2285-2287). Kept: everything
currently at appH L2199-2287 and L2288 onward.

```latex
\paragraph{The transmission data of the doubling gluing (identification; not closure).}
Keep the setting of the paragraph on the interface-deformed cone operator. The doubling gluing
identifies the field across the slice by the recorded pairing, with the fibre glued without
rotation, and doubles the coefficient fields. On the replica cover this is an identification of
the field by the pairing, not a point interaction at the rays: the field is a section of the cover,
continuous across each ray, and the doubled coefficients enter as a bounded jumping potential. The
one-loop operator is the Friedrichs extension of the doubled-coefficient form, so the normal
derivative is completed continuously. In the dictionary of the interface-deformed cone operator
the transmission data are therefore \(\tau=1\) and \(\sigma=0\) at every ray, the unique member of
the uniform family with trivial jump matrix, with the cyclic monodromy as the sector condition and,
for the Dirac fields, the recorded monodromy \((-1)^{n+1}\), which the matrix algebra forces. The
attractive uniform data with \(\tau=1\) and \(\sigma<0\), for which the radial form is unbounded
below, are therefore not the data of the doubling gluing; the angular spectrum is the free cone
lattice \(\mu^2=(k/n)^2\), non-negative, and the radial form is bounded below. These statements are
for the flat cone of angle \(2\pi n\), the scalar and Dirac sectors with the recorded gluings, the
uniform transmission data, and the Friedrichs extension of the doubled-coefficient form. They do
not treat the connection sector's index-dependent transmission data, the non-radial backgrounds,
the matrix-fibre lift, the Dirac half of the locality assumption, or the polyhomogeneous expansion,
and they do not establish fixed-volume stationarity of the tensor block. Problem~B remains open
and PROGRAMME CONDITIONAL.
```

**Bibliography.** No new `\cite` is required by the paragraph (it cites only recorded NAMCG
structure). If the integrator wishes to place the identification against the published interface
classification, the six verified records in `bib-insert-r1.bib` are available; none is needed for
the paragraph as drafted.

**Stale passages elsewhere.** None. The item-235 payload's scope sentence remains accurate; the
paragraph on directions with \(c_{--}\neq 0\) (appH L3031, Assumption L) is unchanged and now has a
named domain to invoke. No equation is removed or replaced.

## Verification scripts

`proposals/236-b-identify-gluing-transmission-data/verify236_r1.py` (sha1
`096dd3d7e6eeb2afe2fc95bead3c7e7b28bbb90f`), output saved to
`verify236_r1_output.txt` (sha1 `c49e5192138365ee03f591a354bfe5d7585db3ab`). **17/17 checks PASS.**

- **A** (identified data): A1a \(\det J=1\) (Wronskian conserved); A1b \((1,0)\Rightarrow J=\mathbb 1\);
  A2 \(T(\mu)|_{(1,0)}=2\cos(\mu\pi)\) (symbolic); A3 transversal branch roots on the lattice
  \(\mu\in\mathbb Z/n\), \(n=2..6\); A4 spectrum non-negative; A5 no attractive root
  (\(T(\mathrm i\nu)=2\cosh(\nu\pi)\ge 2\)).
- **B** (obstruction): B1 teeth — for \(\sigma\in\{-0.01,-0.1,-0.5,-1,-2,-6\}\) the \(k=0\) root
  \(\nu\) solves \(T(\mathrm i\nu)=2\) **and** \(\tanh(\nu\pi/2)=|\sigma|/(2\nu)\) (item-235 identity
  cross-checked), \(\mu^2=-\nu^2<0\); B2 at \(\sigma=0\) no attractive root.
- **C** discrete confirmation: circle-Laplacian eigenvalues converge to \((k/n)^2\), \(n=2,3,4\).
- **D** Dirac: D1 monodromy \(-e^{2\pi\mathrm i n(\pm 1/2)}=(-1)^{n+1}\), \(n=1..7\); D2 cone orders
  \(|j/n\pm 1/2|\) non-negative.
- **E** radial: E1 \(\lambda=1/4-\mu^2\le 1/4\) for \(\mu^2\ge 0\); E2 teeth — \(\mu^2<0\Rightarrow\lambda>1/4\).
- **F** F1 \((1,0)\) is the unique uniform-family point with \(J=\mathbb 1\).
- **G** positive controls (must FAIL on injected error): wrong \(T(\mu)\) coefficient; injected
  negative mode; attractive root at \(\sigma=0\). All three caught.

**Teeth confirmation (off-default, item-117 lesson).** An independent probe (not in the saved
script) re-ran the obstruction solver at \(\sigma\in\{-3.7,-0.037,-12.5,0,0.5,3.0\}\): the attractive
root fires **exactly** for \(\sigma<0\) (\(\nu=1.8607,\ 0.1091,\ 6.2500\); \(|T(\mathrm i\nu)-2|\le
6\times10^{-8}\)) and never for \(\sigma\ge 0\). An earlier version of the solver used
\(\tanh(\nu\pi/2)=|\sigma|/(2\nu)\) and wrongly fired for \(\sigma>0\); it was replaced by a direct
solve of \(T(\mathrm i\nu)=2\), and the control now asserts the verdict flips with the sign of
\(\sigma\). Parameter range: \(n=2..6\), \(\sigma\) over \([-6,-0.01]\) plus the off-default probes.

**Reproduction pack.**
```
cd <repo-root>
python proposals/236-b-identify-gluing-transmission-data/verify236_r1.py
# expected: "RESULT: all 17 checks PASS."  exit code 0
python scripts/citecheck.py proposals/236-b-identify-gluing-transmission-data/bib-insert-r1.bib
# expected: six VERIFIED lines (Krainer2021 VERIFIED after the title/author correction)
```
Invariant outputs: A2 reduces to \(0\); A3 lattice residual \(<10^{-5}\); B1 residuals
\(|T(\mathrm i\nu)-2|,|\tanh(\nu\pi/2)-|\sigma|/(2\nu)|\le 10^{-8}\); E1/E2 sign of \(\lambda-1/4\);
F1 unique solution \(\{\tau:1,\sigma:0\}\).

## Decisions Taken

- **D1 (route).** Followed scout route R1 (interface extension theory) as the classification home
  and R3 (cone calculus / Krainer) as the way to name the extension, but kept the derivation
  NAMCG-internal: the identification is derived from the recorded doubling structure, not imported
  from the literature. Rejected: importing a published transmission-condition theorem as the result
  (none exists for an interface through a conical stratum — the scout's dated absence note).
- **D2 (framing).** Framed the result as a **positive identification** of the gluing data (missing
  input (2) supplied), not as an extension of the item-235 no-go. The bounded consequence (the
  \((\tau,\sigma)\neq(1,0)\) family is not the NAMCG operator) is recorded honestly but is not the
  headline. Rejected: presenting the result as a no-go about the model class (deprioritized by the
  2026-11-20 directive).
- **D3 (scope).** Restricted the identification to the scalar and Dirac sectors with the recorded
  gluings; the connection sector's index-dependent transmission data and the 4D matrix-fibre lift
  are recorded as open steps rather than compressed into a guess. Rejected: asserting a
  connection-sector \((\tau,\sigma)\) value that the recorded structure does not supply.
- **D4 (payload).** Drafted one insert-only conditional paragraph; did not edit the item-235 payload
  or the Assumption-L paragraph. Rejected: rewriting the item-235 scope sentence (it is accurate).
- **D5 (script correctness).** Replaced the \(|\sigma|\)-based attractive-root solver with a direct
  solve of \(T(\mathrm i\nu)=2\) after the off-default probe showed the former fired for \(\sigma>0\).
  This is a correction to my own tool, recorded here and in the verification section.

## Milestone assessment

**Routine — no `MILESTONE.md` trigger fires.** The identification supplies a named missing input
(2) and is derivation-grade within the stated model, but it is a **conditional** result (claim 3,
the Friedrichs-extension step, is an assumption about the NAMCG path integral), it does not derive a
critical-path step from the matrix theory without new unsupported inputs, it closes no missing link
(Problem B's polyhomogeneity/locality proof is untouched), and it proposes no label change. It is a
consequential dependency resolution on the record, in the class of the accepted items 231-235. The
gatekeeper decides; nothing here is inflated to that bar.

## Status-label recommendation

Critical-path list re-derived from `ch17-agenda.tex` L121-137 and the problem-ledger appendix at
the current full-GR / matrix-derived scope: Chapter 17 requires **A, B, C, D1, E, F, G-derived and
N**; H, I and J remain optional within their stated scopes. Consistent with CLAUDE.md rule 1 and the
frontier record.

**No label change is recommended.** Problem B remains `OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL`
(appH L2203-2205). The proposed paragraph ends with the existing scoped status sentence and changes
nothing.

## Author decision needed

None. (The identification is within the NAMCG core; the Friedrichs-extension step is a
field-theoretic assumption flagged as conditional, not a core change; no scope, label or Chapter 17
change is proposed.)

## Remaining open step

To move from this identification to anything bearing on Problem B, in dependency order:

1. **Discharge the conditional step (claim 3).** Establish from the NAMCG matrix action / replica
   path integral that the one-loop operator is the Friedrichs extension of the doubled-coefficient
   form (equivalently, that the domain at the rays is the regular scalar domain of appH L2394 and
   not a different self-adjoint realization). This is the load-bearing assumption of the
   identification.
2. **Connection-sector transmission data.** Derive the index-dependent transmission data of the
   connection sector (the chart reflection flips the sign of the normal one-form component; the
   pairing acts on the internal index), which the recorded structure does not yet supply as a
   \((\tau,\sigma)\) or operator-domain value.
3. **Per-ray / non-uniform data (avenue 2).** Extend to ray-dependent \((\tau_j,\sigma_j)\), the
   case the \(R_\pi\) and inversion-\(I\) symmetries (appH L3018, L3031) actually impose off the
   rotation-invariant directions; the identification here is uniform because the rotation-invariant
   directions force uniformity.
4. **4D matrix-fibre lift (avenue 3).** Whether the identification survives the lift (matrix fibre,
   background \(\Theta\), ghosts).
5. **Polyhomogeneous expansion (missing input 1, avenue 5).** Now redirected: the contact terms come
   from the jumping potential and the conical delta, not from an interface condition; the named
   extension must avoid the Kirsten-Loya-Park / Vertman pathological regime. Gated on 1-4.
6. **Dirac half of L (missing input 4).** Not touched.

Ranked derivation-first per the 2026-11-20 directive: item 1 is the only avenue whose success
criterion is positive derivation-grade data for the *same* named missing step (it would convert the
conditional identification into an established one); items 2-3 are its natural extensions; items 4-6
are gated on them.

## Special instructions for the gatekeeper

- **Scope limits.** The paragraph is for the flat cone of angle \(2\pi n\), the scalar and Dirac
  sectors with the recorded gluings, the uniform transmission data, and the Friedrichs extension of
  the doubled-coefficient form. It must **not** be asserted to (i) close Problem B, (ii) treat the
  connection sector's index-dependent data, the non-radial backgrounds, the matrix-fibre lift, the
  Dirac half of L, or the polyhomogeneous expansion, (iii) establish fixed-volume stationarity of
  the tensor block, or (iv) change any status/priority/completion label.
- **The load-bearing conditional step is claim 3** (the Friedrichs extension). Please re-derive it
  or reject it; the whole identification rests on it. If it is rejected, claims 4 and 7 fall with it
  and the proposal reduces to the recorded structure (G1)/(G2) plus the open steps.
- **Do not accept an overclaim** that the item-235 model class is "irrelevant": the correct statement
  is that its \((\tau,\sigma)\neq(1,0)\) members are not the NAMCG operator, while the family remains
  a valid toy model and the \((1,0)\) point is its non-obstructed member.
- **Re-check the teeth.** The attractive-root solver was corrected this round (D5); please re-run
  the off-default \(\sigma\)-sign probe and confirm the verdict flips exactly with \(\operatorname{sgn}\sigma\).
- **Re-verify the anchor** against the live tree (the item-235 integration moved text; the anchor
  heading `\paragraph{Which first law is established` is unique up to whitespace normalization), and
  confirm the paragraph adds no Overfull \hbox above 2pt (right-margin discipline; the single
  display \(\tau=1,\sigma=0\) is short, but the inline \(\mu^2=(k/n)^2\) and \((-1)^{n+1}\) should be
  checked).
- **Citations.** The six bib records are VERIFIED by `citecheck.py` (record exists and matches);
  this is not a claim that any of them supports a specific NAMCG statement. The paragraph as drafted
  cites none of them.