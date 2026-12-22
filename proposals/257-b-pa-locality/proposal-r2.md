# Proposal 257-b-pa-locality, round 2

## r1 -> r2 diff summary (review-r1 findings)

| Finding | Severity | Change in the payload (payload_src_r1.tex -> payload_src_r2.tex, by `make_src_r2.py`, each replacement asserted exactly once) |
|---|---|---|
| F1 | major | Snippet (a) applied verbatim. The sentence starting "At \(j=0\) the only datum ..." now says the doubled metric is the double of the half-space. It is continuous across Pi in coordinates normal to Pi, and its chart components with one index normal to Pi change sign. The frozen model is the n-sheeted cover of the double of a half-space with constant G(y), which is R^4 with that metric (piecewise-linear isometry, `verify_double_r2.py`). Snippet (b) applied verbatim: "gives the doubled data a kink on \(\Pi\), or a jump of a coefficient of dimension at least one, and the normal of \(\Pi\) is then a preferred direction;". |
| F2 | major | Snippet (c) applied verbatim after "Equations~(48)--(49) of~\cite{Solodukhin2011}". H_loc is now tied to the existing locality assumption for jumping coefficients: appH L3933, paragraph "The reduced density matrix along directions that break the reflection of the slice", which lies below the insertion point, so "below" is correct. That assumption now covers the closed surface. |
| F3 | minor | "gives the value \(-0.0108\) at \(n=2\)" became "gives about \(-0.01\) at \(n=2\), near the value \(-0.0108\) of the corresponding Bessel problem". FEM h-extrapolation gives -0.00786 / -0.00978, and the Bessel value is -0.01080. The quoted-decimals guard is now {-0.01, -0.0108}, and the quote-check has 3 new evidence rows. |
| F4 | minor | Snippet (d) applied verbatim as the first sentence of the closing paragraph. The phrase "with the local expansion assumed above in its place" is removed. |
| F5 | minor | "If the limits depend on the configuration" became "If the limits depend on the configuration and enter pointwise". |
| F6 | minor (style) | No action, as the review directs. |
| S1, S3 | scan | No payload change. S3 is addressed by snippet (c), because the new paragraph now names the L3933 assumption that L3759 is read with. S1 is recorded as a follow-up below. |
| S2 | scan | **Not folded in.** F2 is fully met by snippet (c): the new paragraph now points to the existing assumption and does not restate it. Re-anchoring L3739 ("is then a sum ... \cite{Solodukhin2011}") would change the evidential tier of an integrated passage, a second hunk with its own anchor. It is recorded as follow-up FU-1 (see Remaining open step). |

Nothing else changed: the anchor, the labels, the citation, the closer and the scope sentences are all as in r1. The mathematics of r1 is unchanged. The only changes are the five wording corrections, and none adds an assumption.

## Result

**Unchanged from r1 in substance. The gatekeeper verified it: ACCEPT WITH REQUIRED REVISIONS.**

**Setting.** The Poisson limit, the Euclidean section, the Gaussian order, one loop, the bosonic sectors with n_D = 0 and α = 1. The doubled reduced density matrix of the Dirichlet-to-Neumann paragraph, with a smooth bounded region D of the slice Π in place of the wedge.

**Result.** The LUV² term of the replica entropy is (A_G(∂D)/48π) Σ w tr𝕀 Λ². This is the flat-cone coefficient times the area. It holds for every smooth bounded D and every regular background, with no symmetry about ∂D. It rests on two hypotheses:

- **(H_loc)** the local expansion of the relative heat trace on the cover. For smooth data this is the structure of Solodukhin 2011, eqs. (48)-(49). For coefficients that jump across the slice it is the existing appH locality assumption (L3933), here for the closed surface ∂D (new in r2, F2).
- **(H_Λ)** constant proper-time limits, or limits that depend on ρ alone, at first order on δρ = 0 about the constant block (F4).

**Ingredients.**

- **The weight is removed exactly.** Conjugation by ρ^{-1/2} maps the operator to −∇²_G + E. The flat connection ω = ½dσ disappears, and the identity holds on every cover.
- **Frozen tangent cone.** At dimension 0 the only datum is G on ∂D. The doubled metric is the double of a half-space, which is isometric to (ℝ⁴, G(y)) by a piecewise-linear map (F1). All other data have dimension ≥ 1. This includes jumps of connection coefficients and kinks.

**Consequence.** Item 256's small-ball equivalence then holds with its premise replaced by H_loc + H_Λ. The equivalence is: fixed-volume stationarity of the LUV² term ⇔ the linearised tree-level equation, on δρ = 0, at first order.

**Bounded finding.** Suppose the proper-time limit depends on the Θ-magnitude of eq:LUV-def at fixed ρ. Then, off the isotropic locus, stationarity fails along the constant relative rescaling. Odd data allow an order-LUV term on ∂D, which is not computed.

**Not established.**

- Equality with the ass:EE entropy.
- A matrix-algebra bounded-region subsystem.
- A proof of H_loc.
- The electric centre, the limits and the coefficient (F-gated).
- Moyal corrections, the log and finite terms, Dirac fields, second order.

Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

- **Problem B** (appH L2202-2205, re-read on the live file, sha1 9cc220aa…): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." This agrees with ch17 dependency item 5 and completion item 2 (L707-710). No discrepancy. The gatekeeper confirmed this in review-r1.
- **Original target** (appH L2225-2234): derive δS_D = 0 for fixed-volume variations from the microscopic dynamics, together with the area term's relation to the emergent metric.
- **This package:** premise P_A of item 256 (locality of the LUV² term for bounded regions). This is frontier key `B.stationarity-pa-locality-rho-weighted-cut-edge-sector`.
- **Dependencies:**
  - the coefficient value is F-gated (appH L3202-3205);
  - the DERIVED label is A-gated (ch17 L671-676);
  - the Lorentzian reading is E-gated (ass:lorentzian).
- **Classification:** PROGRAMME-CONDITIONAL sub-lemma, not DERIVED.

## Source reading

Digest + targeted reads. The tree is dirty, so I read the working-tree files directly. PRE was re-hashed this round: `chapters/appH-microscopic-proofs.tex` sha1 9cc220aa4c961c1c066ee8fdd0978850ecbeb43c, 1,441,707 B, unchanged since r1 and still equal to the pinned PRE.

**r2 targeted reads, in addition to the r1 reads (listed in proposal-r1.md, Source reading):**

- appH L3736-3765: the L3739 smooth-data expansion with its citation, the L3745-3749 Gauss charge, and the L3759 "Pairing" sentence on coefficients that jump under reflection of the chart alone.
- appH L3915-3935, including the paragraph "The reduced density matrix along directions that break the reflection of the slice (conditional; not closure)" and its locality assumption at L3933: "this is a locality assumption analogous to the second hypothesis of the preceding paragraph, here for coefficients that jump across the slice", with "Terms of odd dimension, among them one of order \(\LUV\), are allowed by this argument and not computed".

That paragraph lies after the insertion point (L2806), so snippet (c)'s "below" is correct.

No unreadable files. 3(c) is not triggered: the package adds one conditional paragraph and changes no definition, assumption, scope statement or status passage.

## Research and reasoning

r1 §§1-8 (proposal-r1.md) stand unchanged, except for the two points below.

### §3, revised (F1): the frozen model with the doubling made geometric

**Setup.** In the chart, the doubled data on H_+ = {x² > 0} are the P-image of the data on H_−. For a constant metric G this is P G P on H_+. Its components G_{2a} (a ≠ 2), the ones with exactly one index normal to Π, have the opposite sign to those on H_−. So the doubled chart metric jumps across Π unless G_{2a} = 0. As the gatekeeper noted, a jump is a dimension-0 datum, so the r1 sentence "which the doubling leaves continuous" was false in chart coordinates.

**The map.** Let n = G⁻¹e₂ be the G-normal of Π and R_G the G-orthogonal reflection across Π. Then M = R_G P satisfies:

- MᵀGM = PGP;
- M fixes Π pointwise;
- M maps H_+ onto H_+.

Hence the map Φ = id on H_−, M on H_+ is continuous, piecewise linear, and carries (doubled chart, doubled metric) isometrically onto (ℝ⁴, G). It also fixes ∂D ⊂ Π, so it lifts to the n-sheeted covers branched over ∂D. Composing with the linear map L, LᵀG(y)L = 1, gives the flat cone C_{2πn} × ℝ² with area element dA_G(y). Snippet (a) states exactly this.

**Checks.** `verify_double_r2.py` checks the above symbolically for a general symmetric G:

- R_G is a G-isometry;
- MᵀGM = PGP;
- M fixes the Π basis;
- M preserves H_+;
- PGP − G is supported exactly on the six one-normal-index components;
- tooth: P alone is not a G-isometry for a generic numerical G.

**Consequences for the j = 0 and j = 1 counting.**

- After the map, the frozen model has no dimension-0 jump. The value of G(y) is the only dimension-0 datum.
- Data odd under the reflection give, in the doubled geometry, either a kink (a jump in first derivatives, dimension 1) or a jump of a coefficient that itself has dimension ≥ 1. Examples are the connection coefficients that jump under reflection of the chart alone (L3759), and the endomorphism (dimension 2).
- Either way Π's normal is a preferred direction at dimension ≥ 1. So a term in s^{−1/2} (order LUV) is not excluded, while the s^{−1} term is untouched. This is snippet (b).
- The conclusion of r1 (the s^{−1} coefficient equals flat-cone × A_G) is unchanged, as the gatekeeper noted.

### §3, revised (F2): what H_loc is, in manuscript terms

H_loc combines two statements:

- for smooth data, the structure that L3739-3743 already records for regular pulled-back backgrounds (with \cite{Solodukhin2011});
- for jumping coefficients, the locality assumption of L3933.

The L3933 assumption is stated for the wedge Σ and for the unbounded part of a first-order insertion. Here it is used for the closed surface ∂D. Snippet (c) says exactly this: "here for the closed surface \(\partial D\)".

The new paragraph therefore adds no third independent assumption. It extends the existing one to closed ∂D and to the full relative heat trace, and it says so. This also gives the conditional reading of the L3759 case (S3): there the flat-cone statement is "not established for them here". Under the L3933 assumption, a jump of a connection coefficient has dimension ≥ 1 and does not enter the s^{−1} term. L3759 is not edited; it remains true as written, since it records what is established without the assumption.

### §5, closing sentence (F4, F5)

**F4.** For limits that depend on ρ alone, the r1 sentence "the premise holds" was unconditional. The limit does not vary only at first order on δρ = 0 about the constant block, which is where item 256 works; at nonconstant ρ, a ρ-dependent limit varies along a ball. Snippet (d) states that domain.

**F5.** A position-dependent s_min inside a trace is a prescription. The words "and enter pointwise" mark it as one. The rescaling counterexample uses a constant δΛ and is unaffected.

### §6, wording (F3)

The FEM h-extrapolation for the singular weight ρ = r at n = 2 gives −0.00786 (s = 0.008) and −0.00978 (s = 0.032). The Bessel–Poisson value is −0.01080 (fem_convergence.out, fem_cone.out). The payload now attributes −0.0108 to the Bessel problem and says the FEM gives about −0.01. The tooth only needs the value to be far from −1/8, which holds either way.

### Literature

There is no change from r1. Solodukhin2011 eqs. (48)-(49) and §3.5 were read in the body, and the gatekeeper re-read them. No new BibTeX entry, so citecheck does not apply.

## Claim classification

| Claim | Class |
|---|---|
| Tr ρ_D^n = cover of the doubled chart branched on ∂D (no rotation symmetry) | standard construction; conditional on the Gaussian path-integral assumptions |
| e^{σ/2}O_s e^{−σ/2} = −∇²_G + E, ω = ½dσ flat, σ = −ln ρ | established identity |
| Heat traces of O_s and −∇² + E agree on every cover (regular ρ) | established (unitary equivalence; form domain preserved) |
| Double of a constant-metric half-space ≅ (ℝ⁴, G) by a piecewise-linear isometry fixing Π; chart components with one normal index flip sign (new in r2) | established identity (`verify_double_r2.py`) |
| s⁻¹ coefficient = tr𝕀 (1/12)(1/n − n) A_G(∂D)/(4π), for any smooth bounded D and regular background | conditional on H_loc (smooth-data structure + L3933 assumption for closed ∂D) |
| No s^{−1/2} term for smooth data | conditional on H_loc |
| Odd data (kink or jump of a coefficient of dimension ≥ 1): s^{−1/2} term not excluded | conjecture-level; numerically supported (2D model); not computed |
| Edge and contact readings keep the A_G(∂D) form | conditional (electric centre and edge symbol are inputs) |
| G-volume per state = (2π)²ρ | established identity |
| Variation of the eq. (LUV-def) magnitude on δρ = 0 off isotropy; rescaling counterexample | established identities; consequence conditional on H_loc and on pointwise entry of the limits |
| Item-256 equivalence without P_A | conditional on H_loc and H_Λ (H_Λ at first order on δρ = 0 about the constant block), plus ass:dictionary, ass:emergent-op, ass:lorentzian |
| Equality with the ass:EE entropy; matrix cut; coefficient value; proof of H_loc | unresolved |

## Proposed changes

**File.** `chapters/appH-microscopic-proofs.tex` only. One insertion; no existing text is replaced or removed.

**Anchor.** Same as r1. Insert immediately before the unique line `\paragraph{The interface-deformed cone operator (model classification; not closure).}`. On the live PRE (sha1 9cc220aa…) this line is at L2806 with count 1, re-verified this round by grep and by the generator. The insertion lands directly after the item-256 paragraph "Small balls in a reflection plane: …" (PRE L2705), with exactly one `\paragraph{` between them. The preceding bytes are the item-256 closer plus a blank line, so the canonical splice keeps the blank-line join.

**References.**

- Labels used, verified by the generator against the chapter label set: `ass:dictionary`, `ass:EE`, `ass:emergent-op`, `ass:lorentzian`, `eq:LUV-def`.
- Cite: `Solodukhin2011`, present in the bib.
- No new label. The in-text pointer "the paragraph on the reduced density matrix along directions that break the reflection of the slice below" names an existing unlabelled paragraph by its title, in house style. No `\ref` is added.

**Stale passages elsewhere.** None are edited; see FU-1 (L3739 tier) and FU-2 (item-256 scope sentence) in Remaining open step.

```latex
\paragraph{Locality of the \(\LUV^2\) term for bounded regions of the slice and the area premise for small balls (derivation within the class; not closure).}
The preceding paragraph takes as premise that the \(\LUV^2\) term of \(S_D\) for a smooth bounded region of a
reflection plane is the flat-cone coefficient times \(A_G(\partial D)\). Keep the Poisson limit, the Euclidean section,
the Gaussian order, one loop, the bosonic sectors with \(n_D=0\), \(\alpha=1\), and the reduced density matrix of the
paragraph on the Dirichlet-to-Neumann data, with a bounded region \(D\) of the slice \(\Pi\) with smooth boundary in
place of the wedge: the integral over the half-space \(x^2<0\) glued to its image under \(P\), or under the reflection
of the chart alone, or the transition matrix of \(\Psi_-\) and \(\Psi_+\). Since the Gaussian action is local in the
chart, \(\operatorname{Tr}\rho_D^n\) is the integral over the \(n\)-sheeted cover of the doubled chart, glued
cyclically across \(D\) and identically across the rest of \(\Pi\), branched along \(\partial D\), with every background
field pulled back. No rotation about \(\partial D\) and no modular flow is used.

\emph{Weight.} For the scalar operator \(\mathcal O_s=-\rho^{-1}\partial_\mu(\rho K^{\mu\nu}\partial_\nu\,\cdot\,)\) put
\(\sigma=\ln(\rho/\sqrt G)\), which is \(-\ln\rho\) since \(\sqrt G=\rho^2\). Multiplication by \(e^{\sigma/2}\) is
unitary from \(L^2(\rho\,\mathrm d^4x)\) to \(L^2(\sqrt G\,\mathrm d^4x)\), and
\[
  e^{\sigma/2}\,\mathcal O_s\,e^{-\sigma/2}=-\nabla_G^2+E,\qquad
  E=\tfrac12\nabla_G^2\sigma+\tfrac14\lvert\mathrm d\sigma\rvert_G^2
\]
(exact): the conjugation removes the connection \(\omega=\tfrac12\mathrm d\sigma\) of the paragraph on Presentation~A
in the Poisson limit, whose curvature vanishes, and \(E\) is the endomorphism recorded there. On the cover \(\sigma\) is
a pulled-back function, single-valued and smooth where \(\rho\) is regular, so the conjugation acts on every cover, and
\(\mathcal O_s\) and \(-\nabla_G^2+E\) have the same heat trace for every \(n\): the weight enters only through \(E\).
The ghost operator is \(-\mathcal O_s\), and the connection operator has the same principal part, with its fibre
connection and endomorphism, on an internal fibre glued without rotation.

\emph{Frozen tangent cone.} Assume that the relative heat trace
\(\operatorname{Tr}e^{-s\mathcal O}|_n-n\operatorname{Tr}e^{-s\mathcal O}|_1\) of each sector on this cover has an
asymptotic expansion in powers of \(s^{1/2}\) from \(s^{-1}\), with coefficients that are integrals over
\(\partial D\) of local expressions in the jets of the data at \(\partial D\), the structure of the expansion of the
entropy for a smooth closed entangling surface in Equations~(48)--(49) of~\cite{Solodukhin2011}
for smooth data, and, for coefficients that jump across the slice, the locality assumption of
the paragraph on the reduced density matrix along directions that break the reflection of the
slice below, here for the closed surface \(\partial D\). Under
\(x\mapsto\lambda x\), \(s\mapsto\lambda^2s\) the coefficient of \(s^{-1+j/2}\) is built from data of total dimension
\(j\). At \(j=0\) the only datum is the value of \(G\) on \(\partial D\): the doubled metric is the
double of the half-space, continuous across \(\Pi\) in coordinates normal to \(\Pi\), although
in the chart its components with one index normal to \(\Pi\) change sign there. At
\(y\in\partial D\) the frozen model is the \(n\)-sheeted cover of the double of a half-space with
the constant metric \(G(y)\), which is \(\mathbb R^4\) with that metric, branched over the tangent
plane of \(\partial D\), and a linear map carries it to the flat cone of angle \(2\pi n\) times a
plane, with area element \(\mathrm dA_G(y)\). Hence, for every smooth bounded \(D\) and every regular background,
\[
  \operatorname{Tr}e^{-s\mathcal O}\big|_n-n\operatorname{Tr}e^{-s\mathcal O}\big|_1
  =\operatorname{tr}\mathbb I\;\frac1{12}\Bigl(\frac1n-n\Bigr)\frac{A_G(\partial D)}{4\pi s}+O(s^{-1/2}),
\]
and with one constant proper-time limit per sector
\[
  S_D\big|_{\LUV^2}=\frac{A_G(\partial D)}{48\pi}\sum_sw_s\operatorname{tr}\mathbb I_s\,\Lambda_{\mathrm{UV},s}^2 ,
\]
the coefficient of the paragraph on the replica cone coefficient. The connections, \(E\), the gradients of \(\rho\), the
extrinsic curvature of \(\partial D\), the curvature of \(G\) and any lack of symmetry of the background about
\(\partial D\) are data of dimension at least one and do not enter this term. For data smooth across \(\Pi\) there is no
scalar of dimension one, the extrinsic curvature entering only through even powers, so the term in \(s^{-1/2}\) is
absent. A part of the data odd under the reflection gives the doubled data a kink on \(\Pi\), or a jump of a coefficient of dimension at least one,
and the normal of \(\Pi\) is then a preferred direction; a term in \(s^{-1/2}\), of order \(\LUV\) in \(S_D\) and supported on \(\partial D\), is then
not excluded, and it is not computed here. A finite-element evaluation on the cover of a disc, for \(n=2,3\) and for
\(\rho\) and \(G\) without any symmetry about the branch point, gives a relative trace that tends to its frozen value
with a remainder of order \(s\); a kink \(\lvert x^2\rvert\) in the data leaves a remainder of order \(s^{1/2}\),
linear in its strength; and the weight \(\rho=r\), singular at the branch point, gives about \(-0.01\) at \(n=2\), near the
value \(-0.0108\) of the corresponding Bessel problem, in place of \(-\tfrac18\), so the regularity of \(\rho\) at \(\partial D\) is used.

\emph{Gauge sector.} For the region \(D\) the Gauss generator of the paragraph on locality of the coupling on the
replica cover has a boundary term on \(\partial D\) that depends on \(\lambda|_{\partial D}\) only. If the algebra is
taken with the electric centre, the edge sector of that paragraph contributes its unit \(-1\) through an edge operator
with the principal symbol of the Laplacian of \(G\) restricted to \(\partial D\), whose heat trace on the closed
surface \(\partial D\) begins with \(A_G(\partial D)/(4\pi s)\); a contact term \(Q_sR_G\) continued with its conical
delta adds \(-(1-n)\operatorname{tr}Q_s\,A_G(\partial D)/(4\pi s)\). Each reading changes the constant that multiplies
\(A_G(\partial D)\), not the form of the term.

\emph{Proper-time limits.} If the limits depend on the configuration and enter pointwise, the frozen model at \(y\) carries their values at
\(y\), and the \(\LUV^2\) term is
\[
  \frac1{48\pi}\sum_sw_s\operatorname{tr}\mathbb I_s\int_{\partial D}\Lambda_{\mathrm{UV},s}^2\,\mathrm dA_G .
\]
On a ball of radius \(\ell\) about \(p\) its first variation contains
\[
  \tfrac{\ell^2}{12}\sum_sw_s\operatorname{tr}\mathbb I_s\,\delta\Lambda_{\mathrm{UV},s}^2(p)+O(\ell^4),
\]
of lower order in \(\ell\) than the area change of the preceding paragraph. The \(G\)-volume per matrix state, \((2\pi)^2\rho\), depends
on \(\rho\) alone, and a limit that depends on \(\rho\) alone does not vary on \(\delta\rho=0\). The magnitude of
Equation~\eqref{eq:LUV-def} depends on \(\Theta\) otherwise: with indices contracted by \(\delta\), its square changes
at first order on \(\delta\rho=0\) about the constant block by \(2\varepsilon\,\theta_1F_{12}(\theta_1^2-\theta_2^2)\),
and along the constant relative rescaling \(\theta_1\mapsto\theta_1(1+\varepsilon)\),
\(\theta_2\mapsto\theta_2(1-\varepsilon)\), which keeps \(\rho\) at first order, by
\(2\varepsilon(\theta_1^2-\theta_2^2)\). Off the isotropic locus, a limit that depends on that magnitude at fixed \(\rho\) therefore makes the
\(\LUV^2\) term vary along a direction that solves the linearised tree-level equation and leaves the area at fixed
volume unchanged.

Under these hypotheses, with constant proper-time limits, or with limits that depend on \(\rho\)
alone at first order on \(\delta\rho=0\) about the constant block, the local expansion assumed
above takes the place of the premise of the preceding paragraph for the replica entropy of this
reduced density matrix at order \(\LUV^2\). On \(\delta\rho=0\) at first order about the constant block, the fixed-volume
stationarity of that term on small balls of reflection planes then follows from the linearised tree-level equation and,
over all reflection planes and points and for \(\mathfrak J_{(1)}\) vanishing at infinity, implies it. These statements
are for the Poisson limit, the Euclidean section, the Gaussian order, one loop, the bosonic sectors with \(n_D=0\),
\(\alpha=1\), regular backgrounds, the doubled reduced density matrix, integer \(n\) with the continuation used for the
commutative cone, and the \(\LUV^2\) term. The region is a region of the chart of the Poisson limit, which uses
Assumption~\ref{ass:dictionary}; its identification with a diamond of Assumption~\ref{ass:EE}, like that of \(G\) with
the emergent metric, uses Assumption~\ref{ass:emergent-op}, and the reading of \(\Pi\) as a time slice uses
Assumption~\ref{ass:lorentzian}. They do not prove the local expansion, do not identify this replica entropy with the
entropy of Assumption~\ref{ass:EE}, do not construct a bounded-region subsystem of the matrix algebra, and do not
derive the electric centre, the proper-time limits or the value of the coefficient, which depends on Problem~F. They do
not treat Moyal corrections at the cutoff, the order-\(\LUV\) term of the odd part, the logarithmic and finite terms,
Dirac fields or second order, and they do not derive Assumption~\ref{ass:EE}.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

The authoritative bytes are `payload_r2_crlf.tex`, which is the LF source `payload_src_r2.tex` normalised to CRLF, plus one trailing blank line, by the kit. The block above is `payload_src_r2.tex` verbatim; `assemble_r2.py` asserted this.

## Verification scripts

All scripts are in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\257-b-pa-locality\`. r1 artifacts are unchanged (`gen_payload_257.py` 49aa7129…, `payload_src_r1.tex` 96addaae…, `payload_r1_crlf.tex` 6d8bc053…, `check_quoted_257.py` 8f10bd5b…).

| Script (r2 new unless noted) | Checks | Re-run | Expected invariant |
|---|---|---|---|
| `make_src_r2.py` | Builds `payload_src_r2.tex` from r1 by the six replacements F1(a), F1(b), F2(c), F3, F5, F4(d), each asserted exactly once | `cd proposals/257-b-pa-locality && python make_src_r2.py` | six "replaced exactly once" lines; `payload_src_r2.tex sha1 086619843926405f13b6abd93a05d04a9af26f54 9579 B` |
| `verify_double_r2.py` | F1 geometry: R_G is a G-isometry; MᵀGM = PGP; M fixes Π; M preserves H_+; PGP − G is nonzero exactly on the 6 one-normal-index entries; tooth: P alone is not a G-isometry | `python verify_double_r2.py` | 8 PASS, `ALL PASS` |
| `check_quoted_257_r2.py` | Every quoted number and closed form in `payload_r2_crlf.tex` is found in a saved output. Adds rows for "about −0.01" (FEM −0.00978 / −0.00786) and for "corresponding Bessel problem" (−0.01080). Perturbed-quote control. | `python check_quoted_257_r2.py` | 14 OK, `CTRL-FIRED`, `ALL PASS` |
| `gen_payload_257_r2.py` | PRE pin; anchor count 1 and adjacency to item 256; kit guards with all 23 positive controls. Extra guards, each with an injected positive control: backslash survival; quoted decimals = {−0.01, −0.0108}; 22 required tokens (13 from r1 plus 9 r2 tokens, one per corrected phrase); forbidden tokens (r1 set plus 5 superseded r1 phrases). POST by slicing; label / Status / Priority / Completion counts. | from repo root: `python proposals/257-b-pa-locality/gen_payload_257_r2.py` | lines below |
| `assemble_r2.py` | Builds this file; asserts the latex block equals `payload_src_r2.tex` | `python assemble_r2.py` | `latex block == payload_src_r2.tex: True` |
| `verify_identities.py`, `fem_cone.py`, `fem_convergence.py`, `fem_sweep.py` (r1, unchanged) | as in r1; not touched by r2 | as in r1 | as in r1 (the gatekeeper re-ran them byte-identically) |

**Generator output** (`gen_output_r2.txt`):

- `payload guards: CLEAN`.
- `CTRL-FIRED` for all 23 kit controls: bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label, display-balance, inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count, closure-claim, process-language, cite, new-label, escape-tail, inline-split, double-backslash-cmd, orphan-name.
- `extra guards: CLEAN`.
- `XCTRL-FIRED` for:
  - backslash-survival (`\rho` -> CR control);
  - quoted-decimals (−0.0108 -> −0.0109);
  - quoted-decimals (−0.01 -> −0.02);
  - missing: the flat-cone display;
  - missing: the F4(d) phrase;
  - forbidden: P_A;
  - forbidden: "which the doubling leaves continuous" (r1 text re-injected);
  - forbidden: "in its place" (r1 text re-injected).

The splice lines:

```
PRE   sha1 9cc220aa4c961c1c066ee8fdd0978850ecbeb43c  1441707 B
INS   sha1 4a8784a47d7b2d2b26bcfbeaab72ce87189175ba  9686 B  CRLF=106
POST  sha1 b06c801a20df0400a88c6faff418020fa58f65dc  1451393 B
anchor PRE line 2806, POST line 2912
payload POST lines 2806-2911
labels / Status / Priority / Completion counts unchanged: 17 / 11 / 11 / 11
```

**Independent POST recompute** (`post_recompute_r2.out`, inline Python: `pre[:i]+payload+pre[i:]` at the unique anchor):

```
PRE  9cc220aa4c961c1c066ee8fdd0978850ecbeb43c 1441707
INS  4a8784a47d7b2d2b26bcfbeaab72ce87189175ba 9686 CRLF 106 bareLF 0
POST b06c801a20df0400a88c6faff418020fa58f65dc 1451393 == appH-spliced-r2.tex: True
payload == CRLF(src)+CRLF: True
preceded by closer+blank: True
```

Size check: 1,441,707 + 9,686 = 1,451,393.

**Compile certificate** (`cert_257_r2_output.txt`). Command, from the repo root: `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/257-b-pa-locality/appH-spliced-r2.tex --probe "Locality of the"`.

```
b06c801a20df0400a88c6faff418020fa58f65dc chapters/appH-microscopic-proofs.tex (1451393 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 603 pages
probe 'Locality of the': 1
control (trailing space injected): git diff --check rc=2 -> FIRED
CERT PASS
```

**Kit selftest:** `python scripts/payload_kit.py selftest` gives `SELFTEST PASS (23 positive controls fired; ...)`.

**Live tree after all runs:** appH sha1 9cc220aa… (unchanged). `git status` is unchanged apart from this folder.

**Right margin:** no new inline formula longer than r1's. The kit's long-inline guard is CLEAN, and the certificate gives 0 Overfull boxes, max 0.000pt.

**Script hashes (sha1, r2):**

- make_src_r2.py d3a56f0e…
- gen_payload_257_r2.py 80ac76e8…
- check_quoted_257_r2.py 66c9abf9…
- verify_double_r2.py bb40d7a3…
- payload_src_r2.tex 08661984…

## Decisions Taken

1. **Snippets (a)-(d) applied verbatim.** I re-derived (a) (see the revised §3 and `verify_double_r2.py`) and found it correct; (b)-(d) are correct as worded. I found no reason to alter any of them.
2. **F3: give both numbers.** The text gives the FEM value ("about −0.01") and attributes −0.0108 to the Bessel problem, rather than dropping the closed-form value, which is the stronger evidence for the tooth. Rejected alternative: quote only −0.0108, which would leave the attribution ambiguous.
3. **S2 (re-anchoring L3739) kept out of this payload.** Snippet (c) is the smallest text that meets F2, and the gatekeeper's F2 requires no edit at L3739. Re-tiering an integrated cited sentence is a separate edit with its own anchor and is best reviewed alone. Recorded as FU-1.
4. **No `\ref` for the L3933 paragraph.** It has no label. Adding one would need a second hunk in an existing paragraph; the house style already names paragraphs by title.
5. **r1 decisions 1-6 stand.** These are: locality lemma as headline; H_loc as a hypothesis; no ρ = c√G route; scout T4 rejected for the fixed-state replica; cutoff fork in the B ledger, not ch08; no new citation.

## Milestone assessment

Routine conditional sub-lemma, as the gatekeeper found in review-r1 (MILESTONE: none). Not M1: the area step rests on the assumed H_loc and H_Λ, and on a replica entropy not identified with the ass:EE entropy. No BREAKTHROUGH is claimed.

## Status-label recommendation

The critical-path list, re-derived from ch17 L700-712 and the appH ledger labels, is A, B, C, D1, E, F, G-derived and N. Affected labels: none. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Author decision needed

None. The optional Chapter 8 convention question of r1 (whether ch08 eq:s-limits should state constant or ρ-only limits) remains a recorded option, not a request. The gatekeeper agreed that Decision 5 resolves it within the B ledger.

## Remaining open step

To close the original target, ranked derivation-first as in r1 and review-r1:

1. **Cut sector.** A relational or spectral-projector bounded-region subsystem of the matrix algebra, with LUV² entropy equal to this replica entropy for LUV⁻¹ ≪ ℓ. This is B.relational-wedge extended to closed ∂D; the KSG constraint applies.
2. **Proper-time limits from the matrix cell count.** A ρ-only cutoff keeps the route. Within the core; derivation-grade relaxation of H_Λ is F/N-gated.
3. **Proof of H_loc for doubled data with kinks and jumps.** Use cone-edge heat-trace expansions. Also compute the s^{−1/2} coefficient and test whether its small-ball first variation vanishes on δρ = 0.
4. **State term and one-loop balance** (H6).
5. **Covariant extension** about nonconstant backgrounds (H3), the τ sector, second order.
6. **Lorentzian reading and equality with ass:EE** (E-gated).

**Follow-up text edits recorded, not in this payload:**

- **FU-1 (S2).** Re-anchor appH L3739 ("The relative heat trace is then a sum … \cite{Solodukhin2011}") so that it reads as the structure assumed for smooth data, citing the same structural statement, rather than as a cited theorem. Proposed for a separate small package; it changes the evidential tier of an existing sentence. Needs its own quote of the anchor and a review of the downstream uses at L3743 ("For every background of this class … is therefore the flat-cone value").
- **FU-2 (S1).** The item-256 scope sentence (L2795-2797) could name fixed proper-time limits, as item 255 does at L2698-2699. Not false as written, since the premise inherits L3255, and the 257 paragraph now states the condition. Optional.

## Special instructions for the gatekeeper

- **Re-verify each finding against the r1 -> r2 diff:** `diff payload_src_r1.tex payload_src_r2.tex` shows exactly six hunks, matching F1(a), F1(b), F2(c), F3, F5 and F4(d).
- **Snippets (a)-(d) are verbatim.** Their line wrapping in the source follows the review text, and TeX output is unaffected.
- **Re-check that "below" in snippet (c) is correct:** the L3933 paragraph lies after the insertion point, PRE L2806.
- **Do not let the text be read as proving H_loc, or as editing L3739 / L3759.** Those passages are untouched.
- **What must not be asserted:** that P_A or ass:EE is derived for the matrix theory, that the coefficient value is fixed, or any label change.
- **3(c) is not triggered.**
