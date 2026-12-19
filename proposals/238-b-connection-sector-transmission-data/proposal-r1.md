# Proposal 238-b-connection-sector-transmission-data, round 1

## Result

The recorded NAMCG structure **does determine** the connection-sector transmission data on the
replica cover, within an explicitly stated hypothesis class. The determination is
**conditional** (one-loop/Gaussian order; the recorded doubling structure; the OS
reconstruction condition as an input; radial block backgrounds; the fibre-inert Gaussian-order
operator structure; the flat-cone model class; even ray count), and it is an identification,
not a closure:

- The pairing selected for the connection-sector reduced density matrix is \(P_\ast\), with
  index map \(L=\operatorname{diag}(-1,1,1,1)\) on the components \(a^\mu\); in the covariant
  variable \(A_\nu=a^\mu\omega_{\mu\nu}\) the same map is the pullback by the chart
  reflection, flipping the normal one-form component \(A_2\) (exact symbolic conjugation,
  general \(F,b\)).
- The doubling gluing identifies the field across every ray by this constant index map, with
  the fibre glued without rotation; the item-237 Friedrichs argument applies per eigencomponent
  because the connection operator's principal symbol is the index identity, its endomorphism is
  bounded on the cover, and the fibre is not rotated by a holonomy. The transmission data are
  \((\tau,\sigma)=(\lambda,0)\) at every ray on each eigencomponent, \(\lambda\in\{-1,+1,+1,+1\}\);
  the full jump matrix is \(L\otimes\mathbb 1\) with determinant one, so the Wronskian is
  conserved and the interface problem stays symmetric although \(\lambda=-1\) lies outside the
  item-235 \(\tau>0\) family.
- Because the ray count \(2n\) is even, \(\lambda^{2n}=1\) for every component: the closure
  monodromy is component-independent and the angular spectrum is the free cone lattice
  \(\mu^2=(k/n)^2\), \(k\in\mathbb Z\), for **every** component (two independent routes: the
  closure route and the item-235 sector equation). The antiperiodic component does not shift
  the lattice; the radial form is bounded below for every component; the item-235 attractive
  obstruction (\(\sigma<0\)) is not the data of any component.
- The even ray count is essential: with an odd number of rays the antiperiodic component would
  close on \((\mathbb Z+\tfrac12)\) instead (verified counterexample) — the hypothesis-class
  boundary of the lattice claim.
- The ghosts carry no block index and the three pairings agree on them, so their data are the
  scalar ones.

This extends the item-236/237 identification beyond the uniform scalar family to the
index-dependent connection sector and supplies derivation-grade input for Problem B's missing
input (2) (frontier edge `B.nonblock-h2-connection-sector-transmission-data`). Problem B
remains **OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL**: the derivation still invokes
Assumption~\ref{ass:dictionary}, so by the Chapter 17 gating it is DERIVED only after
Problem~A is. No status, priority or completion label is changed by this package.

The derivation-first qualification did not trigger: on inspection the plausible outcome was a
positive determination, not a wider no-go, and the package was pursued accordingly.

## Target and status

**Problem** (frontier edge `B.nonblock-h2-connection-sector-transmission-data`,
`reports/graph/frontier.yaml` L4083-4101, pin `df852c9037e0891071839f321b1b84e05e38d720`
verified): chain-3 head, rank 9, state untried; `named_as` review-236-r1 avenue 2 ("Connection-
sector transmission data (index-dependent, outside the uniform scalar family) - needed for the
full Problem-B input (2)") and proposal-r1 item 2 ("the chart reflection flips the sign of the
normal one-form component; the pairing acts on the internal index ... which the recorded
structure does not yet supply as a (tau, sigma) or operator-domain value"); `missing_inputs`
include the scout R2 Fursaev-Miele caveat (lead only); `closable_now`: "yes as a scoped
positive-aimed derivation package".

**Problem B ledger entry** (`chapters/appH-microscopic-proofs.tex`), verbatim:

- L2202-2205: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The
  first-law identity is established, but the stationarity condition for the tensor block is not
  derived."
- L2225-2234 (Missing step): "Derive from the microscopic dynamics the entanglement-stationarity
  condition \(\delta S_D=0\) for the allowed fixed-volume variations, and establish the area
  contribution and its relation to the *emergent* metric without presupposing that metric or the
  fluctuation split of Chapter~5. ... Problem~B therefore remains open, although the fixed-algebra
  first-law identity is established."

**The recorded gap this package addresses** (verbatim):

- Item-236 payload, L2303-2304: "They do not treat the connection sector's index-dependent
  transmission data, the non-radial backgrounds, the matrix-fibre lift, the Dirac half of the
  locality assumption, or the polyhomogeneous expansion, ..."
- Item-237 payload, L2323-2326: "They do not treat the finite-matrix continuum limit, which is
  gated on Problem~A, the connection sector's index-dependent data, per-ray data, the
  matrix-fibre lift, the Dirac half of the locality assumption (the monodromy statement), or the
  polyhomogeneous expansion, ..."

**Chapter 17** (`chapters/ch17-agenda.tex`, pin `76e2d8bfbb938631eae3295fa3caef30097e6e34`
verified), verbatim:

- L664-665 (order): "Problem~B: derive the fixed-volume tensor-block stationarity from the
  microscopic action, not only for conformal variations."
- L674-676 (gating): "A derivation of B or F that still invokes Assumption~\ref{ass:dictionary}
  is DERIVED only after Problem~A is."

**Classification: PROGRAMME-CONDITIONAL.** The gating applies verbatim: this determination
lives in the Poisson-limit chart language that uses Assumption~\ref{ass:dictionary}, and it is
input to missing step (2), not the stationarity derivation itself. Dependencies: item-235 model
class (consumed), item-236 identification (consumed and extended), item-237 Friedrichs
discharge (consumed and applied per component), the pairing-selection paragraph L3094-3109
(consumed), ch17 gating on Problem A (upstream, unchanged).

## Source reading

**digest + targeted reads.** The compact digest `scratch/digest.md` (`e76743ef55e5913b8f73af760f7c1b8efc0da7f5`,
27,659 B) was used for navigation; `make_digest --check` is treated as vacuous on this
permanently-dirty tree, so all load-bearing pins were re-hashed at session start and again at
session end (all four MATCH, listed under Verification scripts). No file was unreadable.

Read IN FULL (the passages cited, edited or relied on):

- `chapters/appH-microscopic-proofs.tex`: L2195-2235 (Problem B entry, status, missing step);
  L2236-2287 (item-235 payload: dictionary, Wronskian/symmetry, sector condition, radial form,
  branch equation); L2288-2307 (item-236 payload: identification, uniqueness, non-treatment
  list); L2309-2328 (item-237 payload: Friedrichs discharge, non-treatment list); L2330 anchor;
  L2394-2425 (replica cone coefficient: flat-cone term, fibre-internal index L2402, contact
  term and bounded endomorphisms L2408, sector table L2417); L2806-2835 (DtN data; heat kernel
  = scalar x fibre identity L2811; caveat list L2815; \(P_\ast\) conditions; ghosts L2831);
  L3057-3092 (doubling structure L3058-3064; Dirac fields and \(P_\ast\) L3079-3092);
  L3094-3114 (pairing selection: gauge transformations L3099-3103; reflected forms and c=-1
  exclusion L3105; consequence for \(\rho_D\) L3107; scope L3109).
- `chapters/ch17-agenda.tex`: L118-142 (Problem B criterion), L636-680 (order and gating).
- `reports/graph/frontier.yaml`: L4083-4101 (the target edge entry) plus header pins.
- Lineage (read, not re-derived): `proposals/236-b-identify-gluing-transmission-data/`
  (proposal-r1, review-r1), `proposals/237-b-discharge-friedrichs-conditional/` (proposal-r2,
  review-r2, verify237_r1.py structure, JOURNAL pattern), `reports/ledger.md` ## 235/236/237
  (pin `d77115495c3f3b986ba11295154a78b7a5080feb` verified), and
  `reports/sme-scout-20261218-0859.md` R2 section (Fursaev-Miele lead; bib key
  `FursaevMiele1997` bib-verified by the scout; the paper's content is NOT independently
  verified in this round).

No full scan is claimed (not required of the researcher; the ordinal-153 full-scan obligation
attaches to the gatekeeper review of this item).

## Research and reasoning

**Step 1 — the pairing is selected (recorded).** On the radial block class
(\(\Theta(\bar x)=\Theta(x)\)) the condition that a pairing map every matrix gauge transformation
\(\delta a^\mu=\Theta^{\mu\nu}\partial_\nu\lambda\) to a gauge transformation forces
\(L(x)=c\,\Theta(x)\,\bar P\,\Theta(\bar x)^{-1}\) (appH L3099-3103), hence
\(L=c\operatorname{diag}(-1,1,1,1)\) for every \(F\) and \(b\); \(c=1\) is \(P_\ast\) and
\(c=-1\) composes it with \(a\mapsto-a\) (L3103). Under the OS reconstruction condition
(L3107: "The reconstruction is an input here", L3109), \(\rho_D\) defined with \(P_\ast\) is the
reduced density matrix of the state prepared by \(H_-\) for the whole content, and the doubled
data depend on neither \(c\) nor the lift (L3107). The positivity of the reflected form of the
field strengths under \(P_\ast\) (positive semidefinite; L3105) excludes \(c=-1\) (negative
semidefinite; L3105). The reflected form on the components \(a^\mu\) itself is indefinite under
\(P_\ast\) (L3105) — the payload must not claim component positivity, and does not.

**Step 2 — the two frontier descriptions are the same map (new, exact).** The frontier names two
effects: "the chart reflection flips the sign of the normal one-form component" and "the pairing
acts on the internal index". In the variable \(A_\nu=a^\mu\omega_{\mu\nu}\) (block class:
\(\omega_{21}=F,\ \omega_{12}=-F,\ \omega_{43}=b,\ \omega_{34}=-b\), giving
\(A_1=a^2F,\ A_2=-a^1F,\ A_3=a^4b,\ A_4=-a^3b\)), the basis change is
\(B=\begin{pmatrix}0&F&&\\-F&0&&\\&&0&b\\&&-b&0\end{pmatrix}\) and the pack verifies exactly
(for symbolic nonzero \(F,b\)) \(B L B^{-1}=\operatorname{diag}(1,-1,1,1)\): the index map flips
exactly the normal one-form component \(A_2\), matching the recorded statement that \(P_\ast\) "is
the pullback of one-forms by the reflection" (L3103). The alternative pairing \(P\) gives
\(B\,\operatorname{diag}(1,-1,1,1)\,B^{-1}=\operatorname{diag}(-1,1,1,1)\): \(A_1\) flips, \(A_2\)
does not — consistent with the recorded "\(P\) is that pullback composed with
\((A_1,A_2)\mapsto-(A_1,A_2)\)" (L3103). This resolves the basis question the frontier left open.

**Step 3 — the ray identification (recorded structure + new consistency checks).** The \(\rho_D\)
construction is the doubled integral: the field is identified across the slice by the recorded
pairing, the fibre is glued without rotation, and the coefficients are doubled and enter as
bounded jumping coefficients (L2290-2293, L3058, L3107). On the replica cover the slice lifts to
the \(2n\) rays \(\chi_j=j\pi\) (L2241). The index map is constant on the radial block class
(L3103), so the identification \(a^+=La^-\) is the same at every ray; \(L\) is an involution, so
the two directions of crossing agree; and \(L^{2n}=\mathbb 1\) (pack B1-B2, exact for \(n=1..8\)),
so the product of the identifications around the circle is the identity and the closure matrix
factors. No point interaction is introduced: the doubled coefficients enter as a bounded jumping
potential (L2292-2294).

**Step 4 — the item-237 argument applies per eigencomponent (new synthesis).** In the frame glued
by \(L\), a section is a single object across each ray. The form domain (closure of smooth
sections under the form norm) forces the identified field to be continuous; the operator equation
then forces the identified normal derivative to be continuous, since a jump would contribute a
surface delta that is not square-integrable (the item-237 argument, L2315-2318). The component-wise
application needs exactly three recorded facts about the connection operator at the Gaussian order:
(i) its principal symbol is \(\tfrac12|p|_G^2\) times the index identity (L3103), so the delta
created by a derivative jump is \(c\,[\partial_n\tilde a]\,\delta_\Sigma\) with the same constant
in every fibre direction and vanishes only if the identified jump vanishes; (ii) its endomorphism
is bounded on the pulled-back cover (L2408), so it creates no delta; (iii) the fibre is not
rotated around \(\Sigma\) by a Levi-Civita holonomy (L2402), and on the constant-background cover
the heat kernel of the connection operator is the scalar heat kernel times the fibre identity at
every proper time (L2811). In the unfolded frame the identified normal derivative continuity reads
\(\partial_n a^+=L\,\partial_n a^-\), i.e. the full jump matrix is \(J_{\mathrm{full}}=L\otimes\mathbb 1\)
(pack E2), and per eigencomponent the item-235 dictionary gives \((\tau,\sigma)=(\lambda,0)\):
\(u^+=\lambda u^-\) forces \(\tau=\lambda\), and \(\partial u^+=\lambda\,\partial u^-\) forces
\(\sigma=0\) (pack E1: the unique member of the uniform family with trivial residual jump is
\((1,0)\) per component in the identified frame).

**Step 5 — Wronskian and symmetry (recorded argument extended by det J = 1).**
\(\det(L\otimes\mathbb 1)=(\det L)^2=1\) (pack A4), so the Wronskian is conserved across every
ray and the recorded symmetry argument (L2248-2251: "The Wronskian is conserved across a ray, so
this family is symmetric for the \(L^2(\mathrm d\chi)\) pairing") applies to the \(\lambda=-1\)
component even though it lies outside the \(\tau>0\) family; the boundary-form cancellation is
verified symbolically for both \(\lambda\) values (pack C5). Only symmetry follows from the
Wronskian identity, while self-adjointness would require the domain/extension argument — which
Step 4 supplies via the Friedrichs extension (L2311-2315).

**Step 6 — closure and spectrum, two independent routes (new).** Route (i), closure: per
component \((JP)^{2n}=\lambda^{2n}P^{2n}=P^{2n}\) since \(2n\) is even and \(\lambda^{2n}=1\)
(symbolic for integer \(n\), pack C1b; numeric \(n=1..8\), pack C1c); the eigenvalue-1 condition
is \(\det(P_{2\pi n}-\mathbb 1)=2-2\cos(2\pi n\mu)=0\) (exact symbolic identity, pack C1a), i.e.
\(\mu=k/n\), \(k\in\mathbb Z\). The full 8x8 fibre closure was verified by multiplying the \(2n\)
per-ray factors directly (no factorization assumed): it equals \(L^{2n}\otimes P_{2\pi n}
=P_{2\pi n}\), with the lattice eigenvalue-1 condition and fibre multiplicity (pack C2). Route
(ii), the item-235 sector equation \(T(\mu)=2\cos(\pi k/n)\) (L2260-2263): every sign-change root
found by a fine scan lies on the lattice and every lattice point satisfies the sector equation
(direct evaluation, covering the tangential roots at targets \(\pm2\)), for \((1,0)\) at
\(n=1..4\) and \((-1,0)\) at \(n=1..3\) (packs C3, C4). Both routes agree: the angular spectrum
is the free cone lattice for every component, and the antiperiodic component does not shift it
(pack C1d: eigenvalue 1 exactly at \(\mu=k/n\) for \(|k|\le 3n\), none at half-lattice, both
\(\lambda\), \(n=1..8\); pack G1: quarter-off-lattice rejected).

**Step 7 — radial boundedness and the obstruction census (recorded thresholds + new scan).**
Every component has \(\mu^2=(k/n)^2\ge0\), so the radial form constant \(\lambda_{\mathrm{rad}}=1/4-\mu^2\)
satisfies the sharp Hardy threshold and the radial form is bounded below for every component
(recorded criterion L2270-2273; scan pack D1). With \(\sigma=0\), \(T(\mathrm i\nu)=\pm2\cosh(\nu\pi)\)
stays outside the sector-target band \([-2,2]\) for every \(\nu>0\) (structural check pack C4b;
sign-change scan pack D2), so the item-235 attractive obstruction does not bite; the recorded
branch equation \(\tanh(\nu\pi/2)=|\sigma|/(2\nu)\) for the \(\tau=1,\sigma<0\) root (L2274-2275)
was re-derived numerically (pack D3/D3b: root found by bisection, branch-equation residual
\(<10^{-9}\)). Census: 0 of 4 components carry \(\sigma<0\) (pack G3).

**Step 8 — the hypothesis-class boundary (counterexample).** With an odd number \(m\) of rays
(circle \([0,2\pi)\)), the closure is \(\lambda^m P_{2\pi}\): for \(m\) odd and \(\lambda=-1\)
the eigenvalue-1 condition becomes \(\cos(2\pi\mu)=-1\), i.e. the antiperiodic component closes
on \(\mathbb Z+\tfrac12\) while the periodic component closes on \(\mathbb Z\) (packs C6, C6b at
\(m=3,5\)). The shared-free-cone-lattice claim therefore fails outside the even-ray class: the
evenness of the replica ray count \(2n\) (L2241) is an essential hypothesis, not a cosmetic one.

**Step 9 — ghosts (recorded).** The ghost operator is \(D_\mu D^\mu=-\mathcal O_s\), and the
scalar and ghost fields carry no index of the block, with the three pairings agreeing on them
(L2831, L3105), so their transmission data are the scalar ones, \((1,0)\).

**Step 10 — the scout R2 caveat is scoped out of this derivation.** The Fursaev-Miele lead
(scout R2; bib key `FursaevMiele1997`, bib-verified by the scout; content not independently
verified this round) concerns heat-kernel **coefficient values** (deficit limits, entropy) for
vector/spin fields on cones. This package derives an **operator-domain/transmission-data**
statement and consumes none of the coefficient values: the domain argument uses the form-domain
structure, the fibre-inert principal symbol, bounded endomorphisms and the absence of fibre
holonomy — all recorded — while the NAMCG structure separately records the fibre-identity heat
kernel on the constant-background cover (L2811) and the flat-cone leading term independent of
connection and endomorphism (L2397-2402). The caveat therefore does not bite the domain
derivation; it remains live for entropy-coefficient targets, which are a different target and
are not proposed here. The payload's non-treatment list names "the heat-kernel deficit limits
beyond the recorded fibre-identity structure" accordingly.

**Step 11 — robustness in \(c\) (not needed for the claim).** The spectral conclusions depend
only on \(\lambda^{2n}=1\), hence are identical for the excluded \(c=-1\) pattern (pack G3) —
consistent with the recorded "the doubled data depend on neither" (L3107). This is recorded in
the proposal as robustness, not in the payload (the recorded positivity already excludes
\(c=-1\); the payload stays minimal).

**Comparison with the original target.** The frontier edge asked whether the recorded structure
supplies the connection-sector data "as a (tau, sigma) or operator-domain value". Answer: yes —
\((\tau,\sigma)=(\lambda,0)\) per eigencomponent, equivalently the operator-domain value
\(J_{\mathrm{full}}=L\otimes\mathbb 1\) (value and normal derivative identified by the index
map) — within the class of Steps 1-9. The edge's `closable_now` assessment ("yes as a scoped
positive-aimed derivation package") is confirmed; the package is that scoped derivation.
## Claim classification

| # | Claim | Class |
|---|-------|-------|
| 1 | Gauge transformations select the pairing form \(L=c\,\Theta\bar P\Theta(\bar x)^{-1}\); on the radial block class \(L=c\operatorname{diag}(-1,1,1,1)\); \(c=1\) is \(P_\ast\); positivity of the reflected field-strength form excludes \(c=-1\) | **Established — recorded** (appH L3099-3105); pack A1/A5/A6 pin the patterns used |
| 2 | \(\rho_D\) for the connection sector is the doubled integral with \(P_\ast\); the doubled data depend on neither \(c\) nor the lift; the reconstruction is an input | **Input — recorded** (L3107; L3109: "The reconstruction is an input here") |
| 3 | \(B L B^{-1}=\operatorname{diag}(1,-1,1,1)\) exactly for general nonzero \(F,b\): the a-basis index map and the A-basis pullback are the same map; the normal one-form component \(A_2\) flips | **Established derivation** — pack A3a/A3b (exact symbolic) |
| 4 | \(\det(L\otimes\mathbb 1)=(\det L)^2=1\): the Wronskian is conserved | **Established** — pack A4 + elementary algebra |
| 5 | The identification at every ray is by the same constant index map; \(L\) is an involution; \(L^{2n}=\mathbb 1\) for \(n=1..8\) | **Established from recorded structure** (constancy L3103; \(2n\) rays L2241) — pack B1-B2 |
| 6 | Per-eigencomponent transmission data \((\tau,\sigma)=(\lambda,0)\); full jump \(L\otimes\mathbb 1\) (value and normal derivative identified by the index map) | **Conditional derivation** — recorded doubling structure + item-237 Friedrichs argument + fibre-inert symbol (L3103), bounded endomorphism (L2408), no fibre holonomy (L2402), heat kernel (L2811); pack E1-E3 |
| 7 | Closure monodromy \(\lambda\)-independent (\(2n\) even); free cone lattice \(\mu^2=(k/n)^2\), \(k\in\mathbb Z\), for every component | **Established derivation within the model class** — pack C1a (exact symbolic determinant identity), C1b/C1c, C1d (\(n=1..8\), both \(\lambda\)), C2 (8x8 direct product), C3/C4 (sector-equation route), G1 |
| 8 | Radial form bounded below for every component; no attractive root at \(\sigma=0\); \(\sigma<0\) data are not the data of any component; branch equation \(\tanh(\nu\pi/2)=\lvert\sigma\rvert/(2\nu)\) re-derived | **Established derivation** — pack D1 (recorded Hardy threshold L2270-2273), C4b/D2 (scans), D3/D3b (root + branch equation) |
| 9 | The interface problem is symmetric at \((\lambda,0)\), including \(\lambda=-1\) outside the \(\tau>0\) family | **Established derivation** — recorded Wronskian argument (L2248-2251) + pack C5 (exact cancellation) |
| 10 | Odd-ray counterexample: the shared-lattice claim fails; the antiperiodic component closes on \(\mathbb Z+\tfrac12\) | **Established counterexample** — pack C6/C6b (\(m=3,5\)): the even ray count is an essential hypothesis |
| 11 | Ghost data are the scalar ones, \((1,0)\) | **Established — recorded** (L2831, L3105) |
| 12 | The Fursaev-Miele caveat concerns heat-kernel coefficient values, not operator domains, and does not bite this derivation | **Conditional scoping** — my reasoning; the scout lead is bib-verified only, the paper's content **not independently verified** this round |
| 13 | ch17 gating: a derivation of B invoking Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A | **Established — recorded** (ch17 L674-676) |
| 14 | The spectral conclusions are invariant under the excluded \(c=-1\) choice | **Established** — pack G3; consistent with recorded L3107 |
| 15 | The determination supplies Problem B's missing input (2); it does not close B | **Established (scope of this package)** — the stationarity condition remains undrived |

Unresolved steps consumed as scope: finite-matrix continuum limit (gated on Problem~A);
non-radial backgrounds; per-ray or non-uniform data; matrix-fibre lift; the Dirac half of the
locality assumption; edge modes of the gauge sector at \(\Sigma\); the polyhomogeneous
expansion; heat-kernel coefficient values (the scout lead, a different target).

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` (Problem B section, `\label{sec:status-B}`).

**Insertion point (insert-only).** Between the end of the item-237 payload and the anchor
paragraph. The item-237 payload ends at L2328 with the sentence
`of the tensor block. Problem~B remains open and PROGRAMME CONDITIONAL.`; L2329 is blank; the
anchor is L2330:

```
\paragraph{Which first law is established (conditional; not closure).}
```

Anchor uniqueness re-verified this session by direct string count: the anchor string occurs
exactly once (count = 1, line 2330), and the contiguous string
`of the tensor block. Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n\paragraph{Which
first law is established (conditional; not closure).}` occurs exactly once (count = 1). The
payload is inserted after the item-237 blank line and before the anchor; it ends with its own
status sentence plus a blank line so the anchor paragraph follows unchanged.

**What is kept.** All existing text is kept: the item-235/236/237 payloads and their scoped
non-treatment statements remain accurate about those paragraphs (each closes its own block);
the anchor paragraph and everything after it are untouched. No equation is removed or replaced.
No existing claim is falsified: the new paragraph records a new result adjacent to the
identification it extends.

**Bibliography:** none. `cite_keys=set()` — the payload cites no literature; "the
reconstruction condition" refers to the OS reconstruction recorded in the adjacent paragraphs
(L3105-3109, which carry the citations). No new BibTeX entries, so no `citecheck` run is
required this round.

**Payload mechanics (deferred to the revision round, item-237 precedent).** The fence below is
the DRAFT text. The revision round will ship canonical CRLF bytes (UTF-8, no BOM), the
`payload_kit` guards with the wrapped-closer `GuardConfig`, the backslash-survival guard, and
the out-of-repo compile certificate (`scripts/payload_kit.py cert`). Every number and identity
in the fence is already pack-verified (mapping in the Verification scripts section).

**DRAFT payload (not for integration until a gatekeeper ACCEPT and the revision round):**

```latex
\paragraph{Transmission data of the connection sector (identification; not closure).}
Keep the setting of the paragraph on the Friedrichs extension forced by the one-loop form,
and add the connection sector with the pairing selected for its reduced density matrix. On
the radial block class the matrix gauge transformations select \(P_\ast\) up to sign and
lift, and the positivity of the reflected field-strength form excludes the negative sign:
the index map on the components \(a^\mu\) is \(L=\operatorname{diag}(-1,1,1,1)\), and in the
variable \(A_\nu=a^\mu\omega_{\mu\nu}\) the same map is the pullback by the reflection of the
chart, which flips the sign of the normal one-form component. The reduced density matrix is
the doubled integral with this pairing: the field is identified across the slice by the index
map, the fibre is glued without rotation, and the coefficients are doubled and enter as
bounded jumping coefficients. The index map is constant on the block class and an involution,
so the identification is the same at every one of the \(2n\) rays \(\chi_j=j\pi\) and its
product around the circle is the identity. At the Gaussian order the principal symbol of the
connection operator is the index identity times \(\tfrac12|p|_G^2\), its endomorphism is
bounded on the cover, the fibre is not rotated around \(\Sigma\) by a holonomy, and on the
constant background cover the heat kernel of the operator is the scalar heat kernel times the
fibre identity. The argument of the paragraph on the Friedrichs extension therefore applies
to each eigencomponent of the index map: the form domain forces the identified jump of the
field to vanish, and the operator equation forces the identified jump of the normal derivative
to vanish. The transmission data are therefore \((\tau,\sigma)=(\lambda,0)\) at every ray on
each eigencomponent of \(L\), \(\lambda\in\{-1,+1,+1,+1\}\); the full jump matrix is
\(L\otimes\mathbb 1\), of determinant one, so the Wronskian is conserved and the interface
problem stays symmetric although the antiperiodic component lies outside the \(\tau>0\)
uniform family; in the covariant variable the normal one-form component is glued
antiperiodically, the tangential components periodically, and the normal derivative is
identified by the same map. The number of rays \(2n\) is even, so the closure monodromy of
every component is that of the periodic component: the angular spectrum is the free cone
lattice \(\mu^2=(k/n)^2\), \(k\in\mathbb Z\), on every component, the antiperiodic component
does not shift the lattice, the radial form is bounded below for every component, and the
attractive uniform data with \(\sigma<0\) are not the data of any component. The ghost
operator is the scalar operator up to sign, and the ghosts carry no index of the block, so
their data are the scalar ones. These statements are for the Poisson limit, the Gaussian
order, one loop, \(\alpha=1\), the radial block backgrounds, the bounded jumping
coefficients, the fibre-inert Gaussian-order operator structure with no holonomy in the
gluing, the pairing selected by the gauge transformations under the reconstruction condition,
and the flat cone model with the fibre identified by the index map. They do not treat the
finite-matrix continuum limit, which is gated on Problem~A, the non-radial backgrounds,
per-ray or non-uniform data, the matrix-fibre lift, the Dirac half of the locality
assumption, edge modes of the gauge sector at \(\Sigma\), the polyhomogeneous expansion, or
the heat-kernel deficit limits beyond the recorded fibre-identity structure, and they do not
establish fixed-volume stationarity of the tensor block. Problem~B remains open and PROGRAMME
CONDITIONAL.
```

**Stale passages elsewhere:** none. The new paragraph does not contradict any recorded
statement; it extends the identification of L2288-2307 to the sector that paragraph lists as
not treated. (The item-236/237 non-treatment lists stay as they are: they scope those
paragraphs, and the new paragraph is a separate record.)

**Right-margin discipline:** every inline math fragment in the payload is short
(longest: `\(L=\operatorname{diag}(-1,1,1,1)\)`); no display formula is needed; no
unbreakable compound exceeds the line. The compile certificate in the revision round will
confirm no Overfull \hbox above 2pt is added.

## Verification scripts

**Files (this folder):**

- `verify238_r1.py` — 30,185 bytes, sha1 `73bc9f3c90fb6cb09b141cc0476616abdeb0516a`.
  44 checks in sections A-G (A: pairing structure; B: ray identification; C: closure and
  spectrum; D: radial form and obstruction; E: uniqueness; F: eight positive controls;
  G: parameter coverage). Dependencies: `math`, `sys`, `numpy`, `sympy` (no scipy).
- `verify238_r1_output.txt` — 5,628 bytes, sha1
  `f6b843be1ca5364efdc29b4a3a40878eb79307c1`. 62 lines; ends with
  `TOTAL: 44 checks, 0 failures` and `ALL CHECKS PASS`; exit code 0.

**Reproduction pack.**

- Command: `cd proposals/238-b-connection-sector-transmission-data && python verify238_r1.py`
  (system Python with sympy and numpy; exit 0 iff every check passes).
- Expected invariant output (mechanically checkable before re-deriving):
  - `TOTAL: 44 checks, 0 failures` and `ALL CHECKS PASS`, exit code 0;
  - `A3a` PASS — the exact identity `B L_* B^-1 = diag(1,-1,1,1)` for symbolic nonzero
    `F b`;
  - `C1a` PASS — the symbolic identity `det(P_{2 pi n} - 1) = 2 - 2 cos(2 pi n mu)`
    (eigenvalue 1 iff `mu = k/n`);
  - `C1d` PASS — eigenvalue 1 exactly at `mu=k/n`, none at half-lattice, `n=1..8`, both
    `lambda`;
  - `C2` PASS — the 8x8 closure built from the 2n per-ray factors equals
    `L^{2n} (x) P_{2 pi n}` and has the lattice eigenvalue at `mu=1/n`, none at `mu=1.5/n`;
  - `C3`/`C4` PASS — the item-235 sector equation routes reproduce the lattice;
  - `D3b` PASS — the attractive root satisfies `tanh(nu pi/2)=|sigma|/(2 nu)` (residual
    < 1e-9);
  - `C6`/`C6b` PASS — the odd-ray counterexample (m=3, 5);
  - eight `F-CTRL` PASS lines (every positive control fires on its injected wrong input);
  - `G1`/`G2`/`G3` PASS — coverage and the census.
- Teeth demonstration (performed this session; corrupted copies written to a temp directory
  outside the repository via `tempfile.mkdtemp`, run, and deleted afterwards):
  - corruption `L_star() -> +Id4` (wrong pairing claim): exit 1, failures
    `A1a A1b A6a A6b` (the pairing-pattern checks catch it);
  - corruption of the closure exponent (`m` -> `m // 2`): exit 1, failures `C1d G1 G3`
    (the spectral checks catch it);
  - all eight built-in F-section controls fired in the real run (a control that does not
    fire fails its own check).
- Pins re-verified at session start and end (all MATCH):
  - `reports/graph/frontier.yaml` sha1 `df852c9037e0891071839f321b1b84e05e38d720`,
    3,502,752 B;
  - `chapters/ch17-agenda.tex` sha1 `76e2d8bfbb938631eae3295fa3caef30097e6e34`, 39,763 B;
  - `reports/ledger.md` sha1 `d77115495c3f3b986ba11295154a78b7a5080feb`, 1,167,119 B;
  - `chapters/appH-microscopic-proofs.tex` sha1 `87c3c02c7abf7f31ee4487815af11f49de324f1a`,
    1,361,047 B.
- Anchor: direct string count of the L2330 anchor = 1; the item-237-end + blank + anchor
  contiguous string = 1 (counts performed this session on the current file bytes).
- Payload-identity mapping (every number/identity in the DRAFT fence -> pack check):
  index map `diag(-1,1,1,1)` -> A1a; pullback/normal flip -> A2/A3a; `det=1` -> A4a;
  constant identification, involution, `L^{2n}=1` -> B1a/B1b/B2; `(tau,sigma)=(lambda,0)`,
  `L (x) 1` -> E1/E2; `\lambda\in{-1,+1,+1,+1}` -> A1a; `2n` even, component-independent
  closure -> C1b/C1c; lattice `mu^2=(k/n)^2`, `k\in\mathbb Z` -> C1a (symbolic, all k) /
  C1d / C2 / C3 / C4 / G1; antiperiodic no-shift -> C1d; bounded below -> D1; no
  `\sigma<0` component -> G3 (+C4b/D2); symmetry at `\lambda=-1` -> C5 (+A4a); ghosts ->
  recorded L2831/L3105 (input, not computed); symbol/endomorphism/holonomy/heat-kernel
  statements -> recorded L3103/L2408/L2402/L2811 (inputs, not computed); `\chi_j=j\pi` ->
  recorded L2241; `2n` rays -> recorded L2241.

## Decisions Taken

1. **Route.** Pursued the positive-determination route. The derivation-first qualification
   did not trigger: the recorded structure does determine the data within the stated class
   (Step 6-9 of Research and reasoning), so the dispatch's STOP condition ("only the same
   no-go in a wider class") did not apply. Rejected alternative: reporting a bounded no-go
   first — there is no obstruction to report; the determination succeeds.
2. **Payload form.** DRAFT fence this round; canonical bytes, `payload_kit` guards
   (wrapped-closer `GuardConfig`, backslash-survival guard) and the out-of-repo compile
   certificate deferred to the revision round, per the item-237 precedent. Every number and
   identity in the fence is pack-verified now. Rejected alternative: deferring the whole
   payload to round 2 — the mathematics is settled and the fence is verifiable as-is.
3. **Notation.** `L` for the index map of the selected pairing (named at first use in the
   payload), `L_*` as in the recorded L2820, `J_full = L (x) 1` for the fibre jump; bases
   named `a^mu` (frame) and `A_nu` (covariant). Consistent with recorded usage.
4. **Ghost sentence included.** One sentence (recorded L2831/L3105) so the paragraph covers
   the whole bosonic content; rejected alternative: omitting it, which would leave the
   "whole content" scope of L3107 partially unaddressed.
5. **Fursaev-Miele caveat.** Scoped out of the domain derivation with the reason recorded
   (coefficients vs domain; Step 10); kept live for entropy-coefficient targets; not proposed
   as a package here. Rejected alternative: importing the caveat as a hypothesis on the
   domain statement — it does not bear on it.
6. **c-invariance robustness.** Kept in the proposal (pack G3), excluded from the payload:
   the recorded positivity already excludes `c=-1`, and the payload stays minimal.
7. **No `\cite` in the payload** (`cite_keys=set()`), per the task rule and the item-237
   integrator note; the reconstruction condition is referenced through the adjacent recorded
   paragraphs that carry the citations.
8. **B1 phrasing corrected during drafting.** The first draft framed the ray identification
   with an even/odd ray distinction; the recorded structure (constant pairing map, L3103)
   makes the identification the same at every ray, and the involution property makes the two
   crossing directions agree. The pack checks the corrected statement (B1a/B1b/B2).

## Milestone assessment

**Routine.** No MILESTONE.md trigger fires from this package: Problem B remains OPEN (the
determination is input to missing step (2), not the stationarity derivation); no status,
priority or completion label changes; no core change; no scope change. The result closes the
frontier edge's research question within the stated class, and the edge's own
`closable_now` assessment anticipated exactly this kind of scoped positive-aimed package —
whether any trigger fires is the gatekeeper's call, not asserted here.

## Status-label recommendation

**None.** Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL (appH L2202-2205,
verbatim), and the ch17 gating (L674-676) applies verbatim: a derivation of B that still
invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is. The current
critical-path list re-derived from ch17 L650-669 and the problem-ledger appendix: D1, C, F,
N, B, G in the stated order, with A and E attackable at any point (L671-676) — consistent
with the standing rules; no label is affected by this package.

## Author decision needed

**None.** No core change, no scope change, no label change, no structural question.

## Remaining open step

What would still be needed to close Problem B's original target (fixed-volume
tensor-block stationarity \(\delta S_D=0\) from the microscopic action):

1. **Problem A (upstream gate).** Until the Assumption~\ref{ass:dictionary} premise is
   removed, any B derivation stays PROGRAMME CONDITIONAL (ch17 L674-676). This package
   transfers to A nothing beyond the shared chart language; the gating is independent of it.
2. **The stationarity derivation itself.** The identified data must be assembled into the
   first-law variation on the cover across all sectors (scalar, ghost, connection, Dirac)
   and shown to vanish for the allowed fixed-volume variations; this package supplies the
   connection-sector and ghost inputs ((tau,sigma)=(lambda,0) per component; (1,0) for
   ghosts) but does not perform the assembly.
3. **The other recorded missing inputs** (all listed in the payload's non-treatment list):
   non-radial backgrounds; per-ray or non-uniform data (the uniformity here is forced by the
   constancy of the index map on the block class — Step 3); the matrix-fibre lift; the Dirac
   half of the locality assumption; edge modes of the gauge sector at \(\Sigma\); the
   polyhomogeneous expansion; the finite-matrix continuum limit.
4. **Hypothesis-class warning for downstream consumers:** the free-cone-lattice conclusion
   is even-ray-specific (pack C6/C6b): any extension to a setting with an odd number of
   branch rays must re-derive the spectrum, since the antiperiodic component would close on
   \(\mathbb Z+\tfrac12\).
5. **Heat-kernel coefficient values** (the scout R2 lead): a different target; unaffected by
   this package's domain results but open on its own.

## Special instructions for the gatekeeper

- **Scope limits — what must not be asserted.** The payload is conditional on: the OS
  reconstruction condition (recorded input, L3107-3109); one-loop/Gaussian order;
  \(\alpha=1\); radial block backgrounds; bounded jumping coefficients; the fibre-inert
  Gaussian-order operator structure (the caveat list at L2815: a holonomy in the gluing, a
  fibre connection in the unperturbed operator, or an operator not invariant under the
  rotation by \(\pi\) breaks the recorded statements); the flat-cone model class; and the
  even ray count \(2n\). The payload must not be read as: closing Problem B; determining
  data for non-radial backgrounds; determining per-ray or non-uniform data; treating the
  Dirac sector; establishing edge modes; giving heat-kernel coefficient values; or applying
  outside the model class.
- **Do not check component positivity.** The recorded reflected form on the components
  \(a^\mu\) is indefinite under \(P_\ast\) (L3105, "with \(a^1\) negative"); the positivity
  used for the selection is that of the field strengths (gauge-invariant probes). The
  payload says "reflected field-strength form" — keep it.
- **Re-derive or spot-check, in priority order:** (a) the component-wise application of the
  item-237 delta argument given the fibre-inert principal symbol — the glued-frame
  derivative identification \(\partial_n a^+ = L\,\partial_n a^-\) (Step 4); (b) the
  closure factorization \((J_{\mathrm{full}}P)^{2n}=L^{2n}\otimes P_{2\pi n}\), which needs
  \([J_{\mathrm{full}},P]=0\) (different tensor factors — trivial, but check the pack C2
  direct-product verification instead of trusting the factorization); (c) the claim that the
  recorded symmetry argument (L2248-2251) depends only on \(\det J=1\), so it extends to
  \(\lambda=-1\) (Step 5); (d) the odd-ray counterexample (C6): confirm the NAMCG replica
  cone always has \(2n\) rays (L2241) so the counterexample sits strictly outside the model
  class; (e) the ghost sentence (L2831, L3105).
- **Pack teeth.** The eight F-section controls fired in the recorded run; the two corrupted
  copies (outside the repo, deleted) exited 1 with the predicted failures. If you re-run,
  expect `TOTAL: 44 checks, 0 failures`, exit 0. Off-default values to try: \(n=1\) and
  \(n=8\) closure rows (C1d), the \(m=3\) counterexample (C6), and the \(\sigma=-1\)
  injection (D3/F4).
- **Ordinal note.** This item would integrate at ordinal 153, which carries the periodic
  full-scan obligation for the gatekeeper review (not for the researcher).
- **Revision round.** If accepted in substance, round 2 ships the canonical payload bytes
  with the `payload_kit` guards and the compile certificate; the DRAFT fence above is the
  text of record for that round unless you require changes.
