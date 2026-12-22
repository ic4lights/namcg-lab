# Proposal 262-b-hlambda-regulator, round 2

## Result

Round 2 revises the r1 package to address review-r1 (ACCEPT WITH REQUIRED REVISIONS: F1 major, F2-F4 minor, F5-F6 optional).
- **Unchanged from r1:** the mathematics. The gatekeeper re-derived all of it (D1-D6 and the small-ball transfer).
- **Changed:** only the wording, the notation and the record.

**What the package establishes.** The setting is the constant block, Gaussian order, one loop, and the bosonic sectors with n_D = 0, α = 1.

- **The observable.** I_δ(D) is the vacuum mutual information of the Jordan-cut algebras A^J_{D_−} and A^J_{D_+}. The separation δ is fixed in the metric G, where G^{-1} = ΘΘ^T and C^{μν} = iΘ^{μν}.
- **Finite-propagation tier (as at the integrated L3025).** I_δ is UV-finite. It is independent of any lower proper-time limit, up to e^{−cδ²Λ²}.
- **Exact.** The planar coefficient is κ_I/δ_G².
- **Frozen-model tier.**
  - For closed ∂D: I_δ = κ_I A_G(∂D)/δ² + …, with no δ^{-1} term for smooth data.
  - At first order and constant G-width: δI_δ = κ_I δA_G/δ² + ….
  - Hence, on small balls, the fixed-volume first variation of the δ^{-2} coefficient is equivalent to the linearised tree-level equation, via item 256.
- **Exact side lemma (Paley-Wiener).** No spectral projection of the slice Laplacian with a finite positive cutoff commutes with 1_D(J_1,J_3,J_4).

**Honest accounting of H_Λ (F1).** The proper-time-limit hypothesis H_Λ is **relocated, not removed**.

- I_δ needs no hypothesis on proper-time limits.
- Its stationarity, however, needs δ to be held constant in G-units. That constancy is a **definitional input**, not a derived property.
- The teeth (S1c) show why it cannot be dropped. A δ tied to the Θ-magnitude of eq:LUV-def fails off the isotropic locus, which is exactly item 257's failure mode for S.
- So in any identification of ½I_δ with the entropy of ass:EE, the choice of δ takes the place of H_Λ.

What the package gains is a change in the form of the hypothesis:
- **before:** a statement about the proper-time limits of a cutoff entropy, which the matrix data do not fix in G-units;
- **after:** a geometric definition stated in matrix data, namely a fixed G-separation of two J-spectral sets.

Whether that definition, or the switch from S to ½I_δ, follows from the microscopic dynamics is **not derived**.

The result is conditional and positive. It closes nothing. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## r1 -> r2 diff table

| # | Change (payload unless stated) | Finding |
|---|---|---|
| 1 | Snippet (a), inserted verbatim immediately before "These statements do not identify": "The separation δ is held constant in G-units by definition and is not derived; … takes the place of the hypothesis on the proper-time limits." | F1 (major) |
| 2 | "Each of the three entropies in it obeys the fixed-algebra first law of this section, so" → snippet (b), verbatim ("In a regularisation in which the three reduced states are density matrices, each of the three entropies obeys …, so") | F2 |
| 3 | "a function of s/δ², the relative trace of the cover of a plane branched at two points," → snippet (c), verbatim ("… built from the relative traces of the covers of a plane branched at one point and at two points,") | F3 |
| 4 | "no spectral projection of the Laplacian of G with a finite cutoff commutes with 1_D(J) for bounded D with interior points" → snippet (d)(i), verbatim: the Laplacian of the metric that G induces on Π, acting on the fields at x²=0, with a finite positive cutoff; 1_D(J_1,J_3,J_4); D ⊂ Π | F4 |
| 5 | "therefore depends on the order in which cutoff and cut are composed" → "therefore requires a choice of the order in which cutoff and cut are composed" (snippet (d)(ii), verbatim) | F4 |
| 6 | κ → κ_I at all 7 sites (2 displays, 5 inline) | F5 (optional; taken) |
| 7 | "An infrared mass μ, as in the upper limit of eq:s-limits" → "An infrared mass μ, of the order of the scale of the upper limit in eq:s-limits" | F6 (optional; taken) |
| 8 | Proposal text (Result, Claim classification, Decisions Taken, Remaining open step) now says H_Λ is relocated into the δ definition. The item-256 equivalence now reads "with no proper-time hypothesis, given the δ definition" | F1 (mirror) |
| 9 | New generator `gen_payload_262_r2.py`; the r1 generator is kept byte-identical. Changes: NEED_WS adds snippets (a)-(d) and the F6 wording; FORBID_WS adds the 6 withdrawn r1 wordings; new guards `kappa-bare` and `kappa-count` (= 7); 4 new XCTRL | hygiene for F1-F6 |
| 10 | New `quotecheck_r2.py`: review snippets verbatim (once each), withdrawn r1 wordings absent (with teeth on the r1 payload), independent INS/POST | verification |
| 11 | Delta-scan findings D-1/D-2 recorded as follow-ups only; nothing added to the payload | D-1/D-2 |
| 12 | Structural recommendations 1 and 2 re-routed as fundamentality leads, not author decisions | gatekeeper routing |

All other source lines differ from r1 only by re-wrapping of line breaks, which TeX ignores. `diff payload_src_r1.tex payload_src_r2.tex` shows only the hunks above.

## Target and status

The r1 entries were re-read for r2 and are unchanged.

- **Problem B (appH L2199-2234).**
  - Ledger label, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."
  - Missing step (L2225-2234): derive δS_D = 0 for the allowed fixed-volume variations from the microscopic dynamics; establish the area contribution and its relation to the emergent metric.
- **Chapter 17.**
  - L664-665: "derive the fixed-volume tensor-block stationarity from the microscopic action, not only for conformal variations".
  - L707-710: B is a lemma only when ass:EE is no longer an assumption, the non-conformal tensor block is included, and ass:dictionary is not used.
  - L672-675: a B derivation that still uses ass:dictionary is DERIVED only after A.
- **Critical-path list (full-GR / matrix-derived scope):** A, B, C, D1, E, F, G-derived, N. No discrepancy with CLAUDE.md.
- **Immediate target:** H_Λ. After item 261 it is the only first-order hypothesis left for item 256's small-ball stationarity (appH L3271-3273).
- **Dependencies:**
  - the coefficient is F-gated;
  - the DERIVED label is A-gated (ass:dictionary off the block);
  - the Lorentzian reading is E-gated.
- **Classification:** PROGRAMME-CONDITIONAL.

## Source reading

**Mode:** digest plus targeted reads, not a full scan.

**Pins.**
- `make_digest.py --check` printed DIGEST CURRENT. On this permanently dirty tree that is not evidence of freshness, so I re-hashed the pins.
- appH: d640b42b36822b3ae781e6cddc87a0b2e0d53c1e / 1,485,028 B.
- bib: 184f5bf78fc2629cce5652ed874ceb6d59ee7423 / 43,674 B.
- Both are identical to r1.

**Read for r2.**
- review-r1.md in full, and JOURNAL.md.
- proposal-r1.md and payload_src_r1.tex in full.
- appH, grepped for the slice conventions snippet (d) uses:
  - Π = {x² = 0} (L2735, L2938);
  - J_1, J_3, J_4 commute with the slice structure (L2940);
  - 1_D(J_1,J_3,J_4) and fields at x² = 0 (L2944-2946).
- A grep confirming that `\kappa_I` is used nowhere in appH.

The r1 reading list (proposal-r1, "Source reading") stands. No unreadable files.

## Research and reasoning

Derivations D1-D7 and numerics N1-N3 are unchanged from proposal-r1. The gatekeeper re-derived them independently and ran them at off-default parameters (review-r1, "Checks performed"). I do not repeat them here. Only the points that the revision touches follow.

### F1: what the δ definition does and does not do

Item 256 uses two properties of the Λ² term: a **constant** coefficient times δA_G|_V on small balls, and the first law. The two functionals compare as follows.

- **For S:** the constant is c·Λ_UV². Its constancy over balls and points is H_Λ.
- **For I_δ:** the constant is κ_I/δ². Its constancy is the statement that δ is the same number in G-units everywhere. That is a choice made in defining the observable.

D2 shows that I_δ needs no lower proper-time limit at all. So the proper-time-limit hypothesis is genuinely absent from the **definition** of I_δ. The stationarity statement, however, needs δ to be constant in G-units, and S1c shows that the natural Θ-magnitude alternative fails. The hypothesis has therefore moved:
- **from:** "the proper-time limits are constant in G-units" (H_Λ);
- **to:** "the separation is constant in G-units" (the δ definition).

Two differences between the two forms are real, and they are why the route is recorded.

1. **Where the hypothesis is stated.**
   - The δ definition is stated entirely in matrix data: G comes from C^{μν}, and D_± are Borel sets of the joint J-spectrum.
   - The proper-time limits of eq:s-limits / eq:LUV-def are fixed by the Θ-magnitude. Item 257 shows that these are **not** constant in G-units.
   - So the matrix data supply the δ definition but contradict the natural H_Λ.
2. **What the hypothesis touches.**
   - The δ definition enters only the regularised area functional, not Γ.
   - Under H_Λ, the same limits would have to serve both S and the effective action.

Neither difference derives the δ definition from the dynamics. Snippet (a) states this in the manuscript text. The proposal's Result, claim table and Remaining open step now say the same.

### F2-F4, F6: checks of the replacement text

- **F2.**
  - On the continuum Jordan-cut algebras the individual entropies are infinite. The first-law statement has meaning for density matrices in a regularisation, and the snippet says so.
  - The conclusion that I_δ obeys the combined first law is unaffected. I_δ is the regulator-removed limit of the regularised combination, and D2 shows that this limit is regulator-independent.
  - I did not add that sentence to the payload. It is not required, and it would add a regulator-limit claim at a tier the paragraph does not argue.
- **F3.**
  - The integrand per unit G-area is (4πs)^{-1}(2m_0(n) − F_n(s/δ²)).
  - 2m_0 is the sum of the two one-point (cone) relative traces, one for D_− and one for D_+ alone. F_n is the two-point trace.
  - The snippet's "built from the relative traces of the covers of a plane branched at one point and at two points" is exact.
- **F4.**
  - **Why r1 was false as read.** The r1 wording "Laplacian of G" with 1_D(J) reads as a 4D statement. There 1_D(J) = 0 for D ⊂ Π, which commutes trivially.
  - **What D6 actually proves.** The proof is on L²(ℝ³) of the slice: the Fourier multiplier of the metric that G induces on Π, and 1_D in the slice variables J_1, J_3, J_4 (L2938-2946). The snippet states exactly that, with Λ > 0.
  - **Why the cutoff must be positive.** At Λ = 0 the projection is 0 and commutes.
  - **"Requires a choice of the order"** is what non-commutation proves. Unequal entropies are not shown.
- **F6.**
  - CMT's statement about relative order (μδ)² ln(μδ) is for a mass term, not a sharp s_max.
  - The new wording ties μ only to the scale of the upper limit, which is all the payload needs.
- **F5.**
  - κ_I is used at all 7 sites. The generator guards against a bare `\kappa` and checks the count of 7; each guard has a firing control.
  - The overlap of δ as variation and δ as separation ("δ(δ_G)/δ³") is left as it is. Both uses are explicit, the review marked the point optional, and renaming the separation would touch every display.

### Literature

- No new citations.
- CMT 1412.6522 is as in r1: body-verified by me in r1, and independently by the gatekeeper (pp. 3-6).
- `citecheck` re-run on namcg-spliced-r2.bib: VERIFIED.
- The scout's R2 sources are still not relied on, and are not independently verified.

## Claim classification

| Claim | Tier |
|---|---|
| Replica-MI formula in the integrated normalisation (D1) | established identity (one loop) |
| UV finiteness; independence from any lower proper-time limit, up to e^{−cδ²Λ²} (D2) | derivation within the class (finite propagation speed, integrated tier) |
| Planar I = κ_I/δ_G² at the constant block (D3) | established (linear map + dilation) |
| No δ^{-1} term for closed ∂D, smooth data (D4) | derived within the class, frozen-model tier; remainder unbounded |
| δI_δ = κ_I δA_G/δ² at first order, constant G-width (D5) | derived within the class, frozen-model tier |
| **δ held constant in G-units** | **definitional input**, not derived; it takes the place of H_Λ in any identification with ass:EE (F1) |
| Small-ball fixed-volume stationarity of the δ^{-2} coefficient ⇔ linearised tree-level equation, with no proper-time hypothesis **given the δ definition** | conditional (frozen-model tier; ass:dictionary off the block, ass:emergent-op, ass:lorentzian) |
| Θ-magnitude-tied width fails off the isotropic locus (S1c) | established (algebra), teeth |
| No spectral projection of the slice Laplacian with a finite positive cutoff commutes with 1_D(J_1,J_3,J_4), for bounded D ⊂ Π with interior (D6) | established (Paley-Wiener), bounded class stated |
| A mode-cutoff entropy of A^J_D requires a choice of composition order | established as a consequence of D6; that the orders give different entropies is **not** shown |
| First law for I_δ via the three entropies | conditional on a regularisation with density matrices (F2) |
| ½I_δ is the entropy of ass:EE | **not claimed** |
| κ_I versus G_eff; κ_I ≠ the heat-kernel coefficient | input from CMT (body-verified statement); relation F-gated and unresolved |
| N1-N3 numerics | numerical consistency checks, not proofs |
| Weighted sum with ghost weights as "MI" | formal one-loop combination, not the MI of a state |

## Proposed changes

### File 1: `chapters/appH-microscopic-proofs.tex`

**Placement.**
- One paragraph, inserted immediately **before** the unique anchor line (PRE L3285, count 1, preceded by a CRLF blank line): `\paragraph{The interface-deformed cone operator (model classification; not closure).}`
- It therefore follows the item-261 paragraph, "The remainder of the first-order relative heat trace …" (PRE L3219).
- No existing sentence is replaced or edited.
- No new labels. The label / Status / Priority / Completion counts stay at 17 / 11 / 11 / 11.

**Bytes.**
- Payload: `payload_r2_crlf.tex`, INS sha1 11c59211aac5b90e10d5b20b72597bddde21f379, 9,552 B, 101 CRLF, 0 bare LF, 0 non-ASCII.
- Source: `payload_src_r2.tex` (LF, sha1 82b1c8631780d8bb2af161beef7fdc3d7df46082).
- PRE d640b42b36822b3ae781e6cddc87a0b2e0d53c1e / 1,485,028 B → POST a373d096cac373a8f8bcaadccb796261187f07da / 1,494,580 B (= PRE + 9,552).
- The payload sits at POST L3285-3385 and the anchor at POST L3386.
- POST was recomputed independently by `quotecheck_r2.py` (plain slicing, no kit). It is byte-equal to `appH-spliced-r2.tex`.

**References.**
- Labels referenced, all verified by the generator against the chapter label set: eq:LUV-def, eq:s-limits, ass:EE, ass:emergent-op, ass:lorentzian, ass:dictionary.
- Citation: CasiniMazzitelliTeste2015 (File 2).

```latex
\paragraph{The mutual information of the Jordan cut at a fixed \(G\)-separation: the area term without proper-time limits (derivation within the class; not closure).}
Of the hypotheses under which the paragraph on locality of the \(\LUV^2\) term gives the fixed-volume stationarity of
that term on small balls, only the proper-time limits remain at first order about the constant block, and limits that
depend on the magnitude in Equation~\eqref{eq:LUV-def} violate it off the isotropic locus. Keep the constant block, the
Gaussian order, one loop, the bosonic sectors with \(n_D=0\), \(\alpha=1\) and the Jordan cut \(\mathcal A^J_D\) of the
paragraph on the bounded-region subsystem. The metric \(G\), with \(G^{-1}=\Theta\Theta^{\mathrm T}\) and
\(C^{\mu\nu}=\mathrm i\Theta^{\mu\nu}\), is fixed by the commutators of the coordinate matrices. For a smooth bounded
\(D\subset\Pi\) and \(\delta>0\) small compared with the size of \(D\), let \(D_-\) and \(D_+\) be the sets of points of
\(D\) and of its complement at distance more than \(\delta/2\) from \(\partial D\) in the metric that \(G\) induces on
\(\Pi\). Both are regions of the joint spectrum of the \(J_\mu\), defined by the coordinate matrices alone. Let
\(I_\delta(D)\) be the mutual information of \(\mathcal A^J_{D_-}\) and \(\mathcal A^J_{D_+}\) in the vacuum, summed over
the components with the weights \(w_s\). In a regularisation in which the three reduced states are density
matrices, each of the three entropies obeys the fixed-algebra first law of this section, so \(I_\delta\) obeys it
with the combination of the three modular Hamiltonians, and \(\tfrac12I_\delta\) is the geometric
regularisation of the entropy at the separation \(\delta\) of~\cite{CasiniMazzitelliTeste2015}.

\emph{No proper-time limits.} With \(T^X_n\) the relative heat trace of the cover glued cyclically across \(X\), the
R\'enyi mutual information is
\[
  I_{n,\delta}(D)=\frac1{2(1-n)}\int_0^\infty\frac{\mathrm ds}{s}\,
  \bigl(T^{D_-}_n+T^{D_+}_n-T^{D_-\cup D_+}_n\bigr)(s),
\]
summed over the sectors. Near \(\partial D_-\) the covers of \(D_-\cup D_+\) and of \(D_-\) agree on balls of radius
\(\delta/2\), and likewise near \(\partial D_+\), so by finite propagation speed the integrand is exponentially small in
\(\delta^2/s\), and the integral converges at \(s=0\). \(I_\delta\) therefore does not depend on the lower proper-time
limits, constant or depending on the configuration, the magnitude in Equation~\eqref{eq:LUV-def} included, up to terms
exponentially small in \(\delta^2\LUV^2\), and no lower limit is needed to define it. An infrared mass \(\mu\), of the
order of the scale of the upper limit in Equation~\eqref{eq:s-limits}, changes the planar coefficient below only
at relative order \((\mu\delta)^2\ln(\mu\delta)\)~\cite{CasiniMazzitelliTeste2015}.

\emph{Coefficient.} For two parallel planes at \(G\)-distance \(\delta\) a linear map carries \(G\) to the Euclidean
metric and a dilation fixes the dependence on \(\delta\): per unit \(G\)-area the integrand is \((4\pi s)^{-1}\) times a
function of \(s/\delta^2\) built from the relative traces of the covers of a plane branched at one
point and at two points, and the mutual information is \(\kappa_I/\delta^2\), with \(\kappa_I\) a number fixed by
the field content. For the closed surface \(\partial D\) the boundaries of \(D_\pm\) are the surfaces
\(u^2=\pm\delta/2\) of the coordinates of the paragraph on
the relative heat trace at the constant block, and the frozen model at \(y\in\partial D\) is the planar one. The terms
of dimension one are odd under the rotation by \(\pi\) of the normal plane about \(y\), which, with the sheets
relabelled \(k\mapsto-k\), exchanges the covers of \(D_-\) and \(D_+\) and preserves that of \(D_-\cup D_+\). Hence
\[
  I_\delta(D)=\kappa_I\,\frac{A_G(\partial D)}{\delta^2}+\dotsb,
\]
with no term in \(\delta^{-1}\), the remaining terms coming from data of dimension two.

\emph{First order.} Perturb the data at first order about the constant block as in the paragraph on the relative heat
trace for perturbed data and keep the shell of constant \(G\)-width \(\delta\). For every reading the coefficient of
\(\delta^{-2}\) involves only the values of \(G\) on \(\partial D\). At first order a constant metric in the frozen
model is the image of \(\bar G\) under an infinitesimal linear map; the maps that fix \(\Pi\) pointwise and the shears
of \(\Pi\) along \(\partial D\) preserve the covers, so only the components tangential to \(\partial D\), through
\(A_G\), and the component normal to \(\partial D\) within \(\Pi\), through the \(G\)-width, enter. The weight, the
endomorphism and the fibre connection enter, after the conjugation of the paragraph on locality of the \(\LUV^2\)
term, only through data of dimension at least one, and not this coefficient. Hence
\[
  \delta I_\delta(D)=\kappa_I\,\frac{\delta A_G(\partial D)}{\delta^2}+\dotsb,
\]
whereas a shell of fixed chart width adds \(-2\kappa_I A_G(\partial D)\,\delta(\delta_G)/\delta^3\) through the change
\(\delta(\delta_G)\) of its \(G\)-width, and a width proportional to \(\LUV^{-1}\) of
Equation~\eqref{eq:LUV-def} adds a term along the constant relative rescaling of the blocks. On small balls, on
\(\delta\rho=0\), the fixed-volume first variation of the coefficient of \(\delta^{-2}\) is therefore
\(\kappa_I\,\delta A_G(\partial D)|_V\): it vanishes by the linearised tree-level equation and, over all reflection
planes and points and for \(\mathfrak J_{(1)}\) vanishing at infinity, implies it, with no hypothesis on proper-time
limits. For data on the covers smooth across \(\Pi\) there is again no term in \(\delta^{-1}\); for kinked doubled
data the kink is even under the rotation by \(\pi\), and a term in \(\delta^{-1}\) is not excluded.

\emph{Mode cutoffs.} At the constant block no spectral projection with a finite positive cutoff
of the Laplacian of the metric that \(G\) induces on \(\Pi\), acting on the fields at \(x^2=0\),
commutes with \(1_D(J_1,J_3,J_4)\) for bounded \(D\subset\Pi\) with interior points, since the Weyl map carries it
to a Fourier multiplier and a function supported in a bounded set with bounded spectrum vanishes. A mode-cutoff entropy of
\(\mathcal A^J_D\) therefore requires a choice of the order in which cutoff and cut are composed; \(I_\delta\) uses
neither.

\emph{Numerical checks.} On a radial lattice for a static slice metric whose radial and angular scale factors
differ at the shell, the mutual information at fixed chart width is 0.4594 times its flat value at the smallest
width, against 0.4624 for \(A_G/\delta_G^2\), 0.7225 for the area alone and \(1\) for the chart width; a localised
endomorphism changes the coefficient of \(\delta^{-2}\) by less than 1~per~cent, and a term in \(R/\delta\) for a ball
of radius \(R\) is absent for the symmetric shell and present for a shell displaced by \(\delta/2\). For a planar shell
two different lattice regulators give half-space entropies per unit area that differ by 39~per~cent and mutual
informations that differ by 0.12~per~cent and 0.04~per~cent at widths of \(8\) and \(16\) lattice spacings. On the plane
of \(X^3,X^4\), with only the matrix basis as cutoff, the mutual information of the blocks \(Q\phi Q\) of a disc and
\(\bar Q'\phi\bar Q'\) of the complement of a larger disc, at fixed separation \(\delta\), grows like the radius,
whereas the entropy of \(Q\phi Q\) grows like the area, and it lies within 4~per~cent of the commutative value at
\(\theta_2/\delta^2=1/18\).

These statements are for the constant block and first order about it, the Gaussian order, one loop, the bosonic
sectors with \(n_D=0\), \(\alpha=1\), the vacuum and readings with data on the covers smooth across \(\Pi\), integer
\(n\) with the continuation used for the commutative cone, and \(\delta\) small compared with \(D\) and with the scale
of the data; the coefficients are obtained from the localisation at \(\partial D\) and the frozen model, and a bound
on the remainder, uniform as the two branch surfaces approach, is not given here. The sum over the sectors with the
weights \(w_s\) is the one-loop combination, not the mutual information of a state, and the gauge sector and its
centre are not treated. The value of \(\kappa_I\) is not the heat-kernel coefficient of the paragraph on locality of the
\(\LUV^2\) term~\cite{CasiniMazzitelliTeste2015}, and its relation to \(G_{\mathrm{eff}}\) depends on Problem~F. Moyal
corrections at \(\delta\) of the order of \(\Theta^{1/2}\), the term in \(\delta^{-1}\) of kinked data, the terms of
dimension two and second order are not computed. Away from the constant block the region is a region of the chart,
which uses Assumption~\ref{ass:dictionary}; the identification of \(G\) with the emergent metric and the reading of
\(\Pi\) as a time slice use Assumptions~\ref{ass:emergent-op} and~\ref{ass:lorentzian}. The separation \(\delta\) is held
constant in \(G\)-units by definition and is not derived; since a separation tied to
Equation~\eqref{eq:LUV-def} fails off the isotropic locus, in any identification with the entropy of
Assumption~\ref{ass:EE} the choice of \(\delta\) takes the place of the hypothesis on the proper-time
limits. These statements do not identify \(\tfrac12I_\delta\) with the entropy of Assumption~\ref{ass:EE} and do
not establish fixed-volume stationarity of the tensor block. Problem~B remains open and PROGRAMME CONDITIONAL.
```

The authoritative bytes are `payload_r2_crlf.tex`. The block above is `payload_src_r2.tex` verbatim; `quotecheck_r2.py` checks this.

### File 2: `bib/namcg.bib` (accepted in r1, unchanged)

- **Insertion:** append CRLF, then `bib-insert-r1-crlf.bib` (sha1 111808182cb90707eb28ec0060d519557bb99441, 368 B). It holds the CasiniMazzitelliTeste2015 entry exactly as in proposal-r1.
- **Hashes:** PRE 184f5bf78fc2629cce5652ed874ceb6d59ee7423 / 43,674 B → POST 4f0008831b07f7c1277f0dd8a5c8a44b17698ada / 44,044 B.
- **POST re-confirmed three ways:**
  - by the generator;
  - by an independent recompute in `quotecheck_r2.py`;
  - `namcg-spliced-r2.bib` is byte-equal to `namcg-spliced-r1.bib`.
- **citecheck:** `CasiniMazzitelliTeste2015    VERIFIED       doi ok; arxiv ok`.

### Stale passages elsewhere

None, as in r1 and as confirmed by the gatekeeper's delta scan.
- L2994-2995 and L3271-3273 concern S and stay true.
- The new snippet (a) agrees with item 261's "only the proper-time limits remain at that order". That sentence is about S. For I_δ the corresponding input is the δ definition, and the payload now says so.

## Verification scripts

The r1 artifacts are untouched. New r2 files:

| File (sha1) | Role |
|---|---|
| `payload_src_r2.tex` (82b1c8631780d8bb2af161beef7fdc3d7df46082) | LF source |
| `payload_r2_crlf.tex` (11c59211aac5b90e10d5b20b72597bddde21f379) | authoritative payload bytes |
| `gen_payload_262_r2.py` (eebeac806d566452b41a2047a40975ca8418e0f0) | r2 generator (the r1 `gen_payload_262.py`, 1e78ae21…, is unchanged) |
| `gen_output_r2.txt` | generator log |
| `quotecheck_r2.py` (5dd1b6519c7fbf93a31e735d23da781a477da457) / `quotecheck_r2.out` | snippets verbatim; withdrawn wordings absent, with teeth; independent POST; proposal latex block == payload source |
| `appH-spliced-r2.tex` (a373d096…), `namcg-spliced-r2.bib` (4f000883…) | spliced files for the certificate |
| `cert_262_r2_output.txt`, `citecheck_262_r2.out` | certificate and citecheck |

The quote-check reads four verification outputs. They are unchanged from r1, and their hashes were re-confirmed:
- mi_radial_262.out: 072273d9…
- planar_regulator_262.out: 2811cfaa…
- moyal_disc_mi_262.out: 5d1d6344…
- teeth_symbolic_262.out: 0e959f0d…

The numerical scripts were not re-run for r2, because no quoted number changed. The gatekeeper reproduced them byte-identically in r1.

### Reproduction pack (run from the repository root)

```
python proposals/262-b-hlambda-regulator/gen_payload_262_r2.py
  expect: PRE d640b42b36822b3ae781e6cddc87a0b2e0d53c1e 1485028; anchor unique at PRE L3285
          bib guards CLEAN; BCTRL-FIRED x6; BIB POST 4f0008831b07f7c1277f0dd8a5c8a44b17698ada 44044 B
          derived quotes {'NUMRATIO': '0.4594', 'NUMPRED': '0.4624', 'NUMAREA': '0.7225', 'NUMEPCT': '1',
                          'NUMSPCT': '39', 'NUMI8': '0.12', 'NUMI16': '0.04', 'NUMMPCT': '4'}
          payload guards: CLEAN; CTRL-FIRED x23 (bom ... orphan-name), 0 DEAD
          extra guards: CLEAN; XCTRL-FIRED x15: backslash-survival, quoted-decimals, missing, forbidden,
            env-balance, display-balance, doubled-backslash, status-count, label-text, ws-missing,
            kappa-bare, kappa-count, ws-withdrawn#r1, ws-missing#a, ws-withdrawn
          POST recomputed independently by slicing: equal; BIB POST recomputed independently: equal
          labels / Status / Priority / Completion counts unchanged: 17 / 11 / 11 / 11
          INS 11c59211aac5b90e10d5b20b72597bddde21f379 9552 B CRLF=101
          POST a373d096cac373a8f8bcaadccb796261187f07da 1494580 B; anchor POST L3386; payload POST L3285-3385
python proposals/262-b-hlambda-regulator/quotecheck_r2.py
  expect: snippet 0..4 count 1 OK; withdrawn r1 wording count 0 OK (x5);
          teeth: all 5 withdrawn wordings found once in r1 payload; teeth: no r2 snippet block present in r1 payload
          INS 11c59211... 9552 CRLF=101 bareLF=0 nonascii=0; POST a373d096... 1494580 (independent); equal
          BIB POST 4f0008831b07f7c1277f0dd8a5c8a44b17698ada 44044 (independent); equal to r2 and r1 spliced bib
          proposal-r2.md latex block == payload_src_r2.tex
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/262-b-hlambda-regulator/appH-spliced-r2.tex bib/namcg.bib=proposals/262-b-hlambda-regulator/namcg-spliced-r2.bib --probe "takes the place of the hypothesis on the proper-time"
  recorded (cert_262_r2_output.txt): rc=[0,0,0,0]; undefined citations 0, undefined references 0, multiply defined 0;
          bibtex Warning-- 0; Overfull hbox total 0, >2.0pt 0, max 0.000pt; 615 pages; probe 1;
          git diff --check rc=0, control FIRED; scratch trees removed; CERT PASS
python scripts/citecheck.py proposals/262-b-hlambda-regulator/namcg-spliced-r2.bib CasiniMazzitelliTeste2015
  -> CasiniMazzitelliTeste2015    VERIFIED       doi ok; arxiv ok
```

**Margins.** The certificate reports Overfull hbox total 0 for the whole document. That covers every changed line: snippets (a)-(d), the F6 sentence, and all 7 κ_I sites, including the inline `\(-2\kappa_I A_G(\partial D)\,\delta(\delta_G)/\delta^3\)`. The kit's `long-inline` guard is CLEAN, and its control fired.

**Teeth for the new guards.**
- `kappa-bare`: one κ_I reverted to κ, which fires.
- `kappa-count`: one extra κ_I appended, which fires.
- `ws-withdrawn#r1`: the r1 phrase "depends on the order" reinstated, which fires the withdrawn-wording guard specifically.
- `ws-missing#a`: snippet (a)'s "takes the place of" replaced, which fires the missing-wording guard.
- `quotecheck_r2.py`: the same matcher finds every withdrawn wording in the r1 payload. This excludes a vacuous matcher.

## Decisions Taken

1. **Snippets (a)-(d) applied verbatim.** I checked each one; none is wrong.
   - (a) states the F1 relocation exactly.
   - (b) gives the precise domain of the first law.
   - (c) gives the exact integrand content, 2m_0 − F_n.
   - (d)(i) is the exact class of the D6 proof; positivity of the cutoff is needed.
   - (d)(ii) is what non-commutation proves.
   - Rejected: rewording (a) to also say what the δ form gains (it is matrix-stated). That is commentary, not a correction, and it stays in this proposal.
2. **F5 taken: κ → κ_I.**
   - It avoids a clash with κ_D, κ_σ, κ_X and the surface gravity. It costs nothing, and a guard checks it.
   - The double use of δ, as variation and as separation, is kept (see the F5 bullet under "F2-F4, F6").
3. **F6 taken,** with the gatekeeper's suggested wording.
4. **"with no hypothesis on proper-time limits" kept** in the First-order sentence.
   - It is literally true: I_δ uses no proper-time limits.
   - Snippet (a), in the same paragraph, now states where the corresponding input sits.
   - Rejected: deleting the phrase, which would understate D2, a genuine derivation within the class.
5. **D-1 and D-2 (delta-scan findings) kept out of this payload.** They concern integrated text outside this package's passage. Both are recorded as follow-ups in "Remaining open step".
   - D-1: the forward reference at L2373 lacks "below".
   - D-2: κ notation crowding. This payload already avoids it by using κ_I.
6. **Structural recommendations routed as fundamentality leads, as the gatekeeper ruled.** Recommendation 1 (MI-regularised ass:EE) and recommendation 2 (R3, a shared spectral cutoff) are not pending author decisions. Both are recorded in "Remaining open step".
7. **Numerics not re-run.** No quoted number changed, and the gatekeeper reproduced the numerics byte-identically.

## Milestone assessment

Routine.
- A positive conditional sub-lemma at frozen-model tier.
- H_Λ is relocated into a matrix-stated definition of δ, not removed or derived.
- Not M1, M2 or M3, and not a breakthrough candidate.

## Status-label recommendation

- **Critical-path list** (ch17 L650-668, L698+; appH ledgers): A, B, C, D1, E, F, G-derived, N.
- **Affected labels:** none. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Author decision needed

None. Per review-r1, the two structural recommendations are fundamentality matters. Under the autonomy directive they are pre-approved provided they keep spacetime emergent, and both do. They are listed below as routing leads.

## Remaining open step

Forked avenues, ranked derivation-first (order as in review-r1):

1. **Uniform two-edge ("colliding edges") remainder bound** as δ → 0. It would lift D4/D5 to item 261's tier. Ungated and positive-aimed.
2. **Fundamentality lead A (STRUCTURAL; full scan).** State ass:EE in MI-regularised form, as the δ^{-2} coefficient of ½I_δ at constant G-separation.
   - This is the step that would let this route count for B.
   - It must carry the F1 accounting: the constancy of δ in G-units becomes part of the assumption's statement and is not derived.
   - Spacetime stays emergent, because δ comes from C^{μν}.
3. **Derive the δ definition** (positive-aimed; it would discharge the relocated input).
   - Show that a matrix-intrinsic separation scale is constant in G-units at first order about the constant block. One candidate is a scale fixed by the J-spectral resolution of the Jordan cut rather than by the Θ-magnitude.
   - Not attempted here. S1c shows that the Θ-magnitude candidate fails, so a different matrix scale is needed.
4. **Smooth-data dimension-two terms** and the ln δ coefficient (lattice value γ ≈ −0.0155).
5. **The Jordan cut away from the constant block,** to remove ass:dictionary from the region. Touches A.
6. **Moyal corrections** in the window δ ~ Θ^{1/2}.
7. **κ_I versus G_eff,** via CMT's Adler-Zee link. F-gated.
8. **Fundamentality lead B (STRUCTURAL): R3,** a spectral cutoff on the matrix □ shared by S and Γ. It would make H_Λ hold by construction rather than by derivation, so it ranks lower.
9. **Bottom (same-no-go class):** the kinked-data δ^{-1} term, and mode-cutoff entropies of A^J_D (the D6 class).

**Follow-ups outside this package:**
- **D-1.** Insert "below" in the forward reference at appH L2373 ("of the paragraph on the Schwinger--Dyson insertion"). Same class as attestation-1 finding 5.
- **D-2.** κ notation crowding in the integrated text: κ_D (L2425), κ_σ (L3072), κ_X, and the surface gravity in ch06. A wording pass only, if wanted.

**To close Problem B's original target,** beyond all of the above:
- ass:EE must be derived and not assumed;
- tensor-block stationarity must be derived from the microscopic action;
- ass:dictionary must be removed.

## Special instructions for the gatekeeper

- **Snippets.** `quotecheck_r2.py` extracts the four ```latex blocks and the inline (d)(ii) string from review-r1.md itself, so no transcription is involved. The comparison is whitespace-flattened. No snippet contains κ, so the κ_I rename does not affect the comparison.
- **Must not be asserted:**
  - that H_Λ is derived or removed (it is relocated into the δ definition, and the payload now says so);
  - that ½I_δ is the entropy of ass:EE;
  - that κ_I is the heat-kernel coefficient, or that it fixes G_eff;
  - that the first-order statements hold at remainder-bounded tier;
  - that the two composition orders give different entropies.
- **Re-check:**
  - margins of the changed lines (the certificate gives Overfull 0 across the whole document);
  - that the 7 κ_I sites are exactly the 7 r1 κ sites (`diff payload_src_r1.tex payload_src_r2.tex`);
  - that bib POST is unchanged at 4f000883… / 44,044 B.
