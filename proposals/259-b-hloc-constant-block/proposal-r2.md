# Proposal 259-b-hloc-constant-block, round 2

## Result

Round 2 applies the gatekeeper's required corrections (review-r1: ACCEPT WITH REQUIRED REVISIONS, M2, F1-F4
required, F5-F6 record-only). The mathematics is unchanged from round 1 and was re-derived independently by the
gatekeeper. What the package establishes:

1. **H_loc at the constant block (derived within the class).** At the constant block, the bosonic Gaussian
   operators act as the flat Laplacian on every component. Let D be a smooth bounded region of the slice Pi, with
   Sigma = dD a smooth closed surface, curved in general. The relative heat trace of the Friedrichs Laplacian on the
   n-sheeted cover of R^4 branched along Sigma is

       T_n(s) = (1/12)(1/n - n) A_G(dD)/(4 pi s) + O(|ln s|),

   with no s^{-1/2} and no s^{-1} ln s term.
   - *Imported.* Existence and exponents of the expansion come from Mazzeo-Vertman (Thm 4.2), whose hypotheses are
     verified here.
   - *Derived, conditional on one step.* The values C_0, G_0 = 0 and C_1 = 0 use the localisation of the trace at
     dD and the parametrix about the frozen model at zeroth and first order. That step is derived here; it is not
     quoted from MV (F2/F5).
   - *Consequence.* This discharges item 257's local-expansion hypothesis at the constant block through s^{-1/2}.
     Item 258's Λ_UV² statement then rests only on the proper-time limits.
2. **Order-Λ_UV term of kinked doubled data (computed, first order about the constant block).**

       S_D|_LUV = -(1/(256 sqrt pi)) Σ_s w_s tr I_s Λ_s ∫_{dD} (4 kappa_sigma + tr k_par + 3 k_nunu) dA_G.

   For a small ball this is -(sqrt pi/16) ℓ² Λ̃ (kappa_sigma + (5/12) tr k)(p) + O(ℓ⁴).
3. **Bounded obstruction, now scoped to its reading (F1).** Take item 257's readings of rho_D that use the doubled
   data of one half-space (P-gluing or chart-reflection gluing). Restrict to the directions with delta rho = 0 and
   J_(1) = 0. On those directions the order-Λ_UV term of the small-ball replica entropy is stationary at fixed volume
   only where the first-order mean curvature of Pi vanishes, and that curvature does not vanish identically.
   - *Readings without the term.* The term is absent from the mean over the two states. At first order it is also
     absent from the replica of the transition matrix of Psi_- and Psi_+, the third reading of the same paragraph. I
     add this as the optional sentence (a'), worded exactly as the gatekeeper gave it.
   - *Where this leaves the route.* The obstruction does not close the Λ_UV-stationarity route of item 257. It closes
     only the single-state doubled readings, within the stated class.

Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change is made and no closure is claimed.

## Target and status

The target is unchanged from r1, and I re-read it for r2.
- **Problem.** Problem B, replica Ward identity (appH `sec:status-B`). Ledger label, verbatim: "Status: OPEN.
  Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the
  stationarity condition for the tensor block is not derived."
- **Original target (appH L2225-2234).** Derive δS_D = 0 for the allowed fixed-volume variations from the microscopic
  dynamics. Establish the area term and its relation to the emergent metric without presupposing that metric or the
  fluctuation split.
- **Chapter 17.**
  - Critical-path sequence, item 5 (ch17 L652-667): "Problem B: derive the fixed-volume tensor-block stationarity
    from the microscopic action".
  - Completion criterion, item 2 (ch17 L695-712): Assumption ass:EE is no longer an assumption, fixed-volume
    variations include the non-conformal tensor block, and ass:dictionary is not invoked.
- **Critical-path set.** A, B, C, D1, E, F, G-derived, N. Chapter 17 and the ledger agree, and the gatekeeper
  confirmed this.
- **Dependencies.**
  - H_loc is the hypothesis of item 257 (appH L2806ff), inherited by item 258.
  - The coefficient value is F-gated.
  - The diamond reading uses ass:emergent-op and ass:lorentzian (E).
- **Classification.**
  - The H_loc sub-lemma is DERIVED within the class, using one imported existence theorem and a
    localisation/parametrix step.
  - Everything bearing on B is PROGRAMME CONDITIONAL.

## Source reading

**Mode: digest plus targeted reads. This is not a full scan.**

**Pins, re-hashed this round:**
- appH `d7bb58c25fa587bd7c9a46f5735d19cff76e58ee` (1,460,721 B) and bib `512f1c1d1c5cf7470142920e3db3db9e0f2f9619`
  (43,314 B).
- Both are identical to the r1 PRE values and to the review's pins.

**Read for r2:**
- review-r1.md in full.
- proposal-r1.md and JOURNAL.md.
- appH L2806-2816: the readings of rho_D. The third reading, "the transition matrix of \(\Psi_-\) and \(\Psi_+\)", is
  confirmed verbatim at L2812.
- appH L3864 and L3884: the reflection paragraph and the earlier transition-matrix statement for the area sector.
- appH L4144 and L4159: the "mean over the two states" lattice checks.

**Carried over from r1, still valid because PRE is unchanged:** all the r1 targeted reads (r1 §Source reading).
The scan obligations 3(b) and 3(c) were discharged by the gatekeeper (review-r1, Source reading).

**Unreadable files:** none.

## Research and reasoning

r1 §§1-8 stand, with the corrections below. Every r1 calculation is unchanged and is not repeated here. For the
derivations see `proposal-r1.md` §3 (H_loc), §5 (kink functional) and §8 (fork analysis), and the gatekeeper's
independent re-derivation in review-r1 "Checks performed".

### R2.1 Correction of the MV attribution (F5, and the basis of F2)

r1 §3(b) said: "The edge coefficients are integrals over Sigma of data at Sigma (MV §4)." **That over-reads
Mazzeo-Vertman.** Their §4 says that the front-face coefficients "typically involve not only similar local
quantities on the edge B and on all of M, but also global quantities over F". MV give existence, the exponents and the
log index set; they do not give jet-locality. The corrected statement of what is imported and what is derived:

- **Imported from MV Thm 4.2.** The flat branched torus is a compact simple edge space. Its metric is asymptotically
  admissible, and the operator is the Friedrichs extension in degree 0. From this, MV give:
  - the existence of the expansion;
  - the exponents s^{-1}, s^{-1/2} and s^{-1} ln s;
  - the remainder O(|ln s|).

  The global fibre datum is the circle of length 2 pi n, whose indicial roots are constant.
- **Derived here (localisation and parametrix at zeroth and first order).** This is not stated by MV.
  - *Localisation.* T_n localises at dD to within O(e^{-c/s}), by finite propagation speed or the Gaussian bound of
    the character decomposition.
  - *Zeroth order.* The frozen model at y is the cone of angle 2 pi n times the tangent plane. Zeroth order of the
    parametrix gives C_0, and dilation then gives G_0 = 0.
  - *First order.* The terms linear in K are odd under the lift of u -> -u, so C_1 = 0 (r1 §3(c)).
  - *Kinked data.* The same localisation and first-order parametrix reduce the s^{-1/2} term of the kinked data to
    the cone. MV do not cover Lipschitz data at all.

Snippet (b) records exactly this division in the payload. Claim 4 of the classification table now reads "derived
from localisation plus dilation", not "locality from MV §4".

### R2.2 Scope of the obstruction (F1) and the transition-matrix reading (a')

**Readings of rho_D.** The locality paragraph (L2810-2812) defines rho_D in three ways:
- (R1) the half-space x² < 0 glued to its image under P;
- (R2) the same half-space glued under the reflection of the chart alone;
- (R3) the transition matrix of Psi_- and Psi_+.

R1 and R2 use the doubled data of one half-space. My r1 obstruction sentence did not say which reading it covered.

**My check of the (a') argument.** Let f be the actual smooth coefficient data. The doubled data of H_- are
f_-(x) = f(x) on H_- and f(Px) on H_+, and f_+ is defined the other way round. Their mean,
m = (f_- + f_+)/2 = (f + P^*f)/2, is the same on both sides, so it is P-even. The data of R3 are f itself, so

    f - m = (f - P^*f)/2.

This difference is P-odd, and it is smooth across Pi because f and P are smooth.

At the constant block P (u^1 -> -u^1) maps Pi to itself pointwise. It lifts to an isometry of the n-fold cover
branched along dD ⊂ Pi: it reverses the cyclic order of the sheets, and the relative heat trace is invariant under it.
The first-order replica functional L is linear and invariant under the lift, so a P-odd perturbation satisfies

    L(f - m) = L(P^*(f - m)) = -L(f - m) = 0.

By linearity, L(f) = L(m) = (L(f_-) + L(f_+))/2. That is the mean over the two states, which vanishes for the
order-Λ_UV term because that term is odd under H_- <-> H_+.

**Numerical control.** The control for "smooth P-odd data give 0 at order s^{1/2}" is the SMO case of
`fem_kink_259.py`: A = (1 + k y) I gives coefficient [-0, -0, -0, -0] (fem_kink_259.out line 6).

**What (a') does not claim.**
- It says nothing beyond first order.
- It does not say R3 is a density matrix or that its replica is an entropy; it is a pseudo-entropy.
- It does not say the matrix vacuum selects R3.

All three remain open (fork 1 below). Including (a') favours the derivation: it records, inside the manuscript, which
reading of item 257 keeps the order-Λ_UV route alive.

### R2.3 Sign convention (F4)

Take the normal n = ∂_{u^1} pointing into H_+. On H_- we have u^1 < 0, so the doubled metric is G_ij - 2u^1 k_ij and
∂_{u^1} g_ij = -2 k_ij. With the extrinsic curvature K_ij = ½ ∂_n g_ij this gives K = -k, as stated. Snippet (d)
fixes that convention in the text. The obstruction does not depend on the sign; the gatekeeper noted this too.

### R2.4 E2 wording (F3)

The L3948 sentence allows only integer powers (dimension 2k) and is set for a plane Sigma. Item 257's assumption is
an expansion in powers of s^{1/2} for closed dD and carries the jump-locality clause. The FU-1 sentence is therefore
the smooth-data case of item 257's expansion, not the same expansion. Snippet (c) was applied verbatim.

### R2.5 Fork list, re-ranked derivation-first (adopting the gatekeeper's ranking)

**Bounded no-go class.** The obstruction holds under all of the following:
- the constant block, at first order;
- bosonic sectors with n_D = 0;
- the Euclidean section;
- constant proper-time limits and the commutative-cone continuation;
- the chart slice x² = 0;
- the doubled data of one half-space;
- small balls.

**Next positive target (not a relaxation).** H_loc for smooth first-order-perturbed data. This is the Λ_UV²
stationarity input of items 256 and 257. It needs a weighted Laplace-type edge expansion, or the same Duhamel
localisation used here. It is the derivation-grade step that this package's method transfers to directly.

**Relaxations, ranked:**
1. **(h1) Transition-matrix or mean reading. Positive-aimed.** At first order the order-Λ_UV term is exactly absent
   (R2.2, now in the payload). Still to derive:
   - that the matrix vacuum selects R3 or the mean;
   - or that its replica quantity is the entropy of ass:EE, or bounds it.
2. **(h3) Lorentzian reading. E-gated.** Reflection-odd Euclidean data continue to imaginary extrinsic curvature, so a
   term linear in them has no real Lorentzian counterpart. This is the analogue of time-symmetric data. The finding
   that transfers to Problem E is the explicit coefficient (4 kappa_sigma + tr k_par + 3 k_nunu)/(256 sqrt pi).
3. **(h6) A first-order maximal preparing slice through p.** A chart deformation x² -> x² - f shifts H_Pi^(1) by
   Δ_Pi f. Still to build: the algebra of the curved-slice Jordan cut. Slice selection by the dynamics is also open.
4. **(h2, h4) Second order and Dirac fields.** These change coefficients only.
5. **(h5) rho-dependent proper-time limits.** No change at first order on delta rho = 0. This is the same no-go in a
   further class, so it goes at the bottom.

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | Gaussian localisation of T_n; torus versus R^4 differ by O(e^{-c/s}) | established (standard) |
| 2 | The branched flat torus is a compact simple edge space with an asymptotically admissible metric | established (derivation here; gatekeeper re-derived) |
| 3 | Existence, exponents s^{-1}, s^{-1/2}, s^{-1} ln s, and the O(\|ln s\|) remainder | input: MV Thm 4.2, hypotheses verified (statement level) |
| 4 | C_0 = (1/12)(1/n - n) A/4pi, G_0 = 0 | derived from localisation plus the zeroth-order frozen model plus dilation (**r2: not "MV §4"**) |
| 5 | C_1 = 0 | derived at the first-order parametrix level (parity); uniform remainder only through MV existence; numerically supported |
| 6 | Order-s^0 structure; b_1, b_2, G_2 | structure conditional on the same localisation; coefficients unresolved |
| 7 | Cone moments m_p(n), closed forms at n = 2, ∂_n m_p(1) | established |
| 8 | First-order kink functional, q = (3/2) m_1 | derived (Duhamel on the exact cone; diffeomorphism identity; FEM; gatekeeper's independent quadratic-form check) |
| 9 | S_D at order Λ_UV and the small-ball formula | conditional: constant proper-time limits, commutative-cone continuation, single-state doubled readings R1/R2 |
| 10 | kappa_sigma = 0 and dK ≠ 0 on delta rho = 0, J = 0 (degree ≤ 3); dK = 0 on P-invariant data | established (exact sympy) |
| 11 | For R1/R2, fixed-volume small-ball stationarity fails at order Λℓ² where H_Pi^(1)(p) ≠ 0 | conditional (on 9); bounded obstruction in the class of R2.5 |
| 12 | The term is absent from the mean over H_±, and at first order from the R3 transition-matrix replica | established (oddness plus the P-isometry of the cover; SMO control) |
| 13 | Any bearing on ass:EE, the Lorentzian reading, or the coefficient value | unresolved (E/F-gated; not claimed) |

## Proposed changes

### E1: `chapters/appH-microscopic-proofs.tex`, new paragraph (insert)

- **Anchor.** Insert immediately before the unique line
  `\paragraph{The interface-deformed cone operator (model classification; not closure).}` (PRE L3015, count 1). That
  places it directly after the item-258 paragraph ("A bounded-region subsystem built from the coordinate matrices: the
  Jordan cut", PRE L2912). Nothing is replaced.
- **Byte source.** `payload_src_r2.tex` (LF, sha1 df800a378a2254d78d4434e354b6274af6ec07ff, 9,479 B) is converted to
  CRLF as `payload_r2_crlf.tex` (sha1 954b1e500e191e70a82f5a111e970f8da3f23eb8, 9,590 B, 111 CRLF, 0 bare LF, no
  BOM). The file is authoritative, and the text below is its verbatim content.

```latex
\paragraph{The relative heat trace at the constant block for a closed entangling surface, and the order-\(\LUV\) term of kinked doubled data (derivation within the class; not closure).}
The paragraph on locality of the \(\LUV^2\) term for bounded regions of the slice assumes a local expansion of the
relative heat trace on the cover branched along \(\partial D\), and the preceding paragraph uses it at the constant
block. There the scalar, connection and ghost operators act as \(\Box\) on every component of a fibre glued without
rotation, and a linear map carries \(G\) to the Euclidean metric and \(\Pi\) to a hyperplane. Let \(M_n\) be the
\(n\)-sheeted cover of \(\mathbb R^4\) branched along the smooth closed surface \(\Sigma=\partial D\subset\Pi\),
\(\Delta_n\) the Friedrichs extension of the Laplacian on \(M_n\), \(\pi\) the projection, and
\[
  T_n(s)=\int_{M_n}\bigl(e^{-s\Delta_n}(x,x)-e^{-s\Delta_1}(\pi x,\pi x)\bigr)\,\mathrm dx ,
\]
whose integrand is exponentially small in \(d^2/s\) at distance \(d\) from \(\Sigma\), by finite propagation speed.

\emph{Expansion.} Place \(D\) in a flat four-torus and branch the torus along \(\Sigma\). With \(y\) on \(\Sigma\) and
coordinates \(u\) of its normal plane, \(u^1\) along the normal of \(\Pi\) and \(u^2\) along the normal \(\nu\) of
\(\Sigma\) in \(\Pi\), the flat metric is
\[
  \mathrm du^2+\bigl(\mathfrak h-2u^2K+(u^2)^2K\mathfrak h^{-1}K\bigr)_{ab}\,\mathrm dy^a\mathrm dy^b ,
\]
with \(\mathfrak h\) the induced metric and \(K\) the second fundamental form of \(\Sigma\) in \(\Pi\); the normal of
\(\Pi\) is parallel, so there are no mixed terms. On the cover \(u\) ranges over the cone of angle \(2\pi n\), so the
branched torus is a compact space with the simple edge \(\Sigma\), fibre a circle, and a metric that differs from the
product edge metric by a term of order \(\lvert u\rvert\), an asymptotically admissible edge metric
in the sense of~\cite{MazzeoVertman2012}. Their heat-trace theorem for the Friedrichs extension gives an expansion in
powers \(s^{\ell-2}\) and \(s^{(\ell-2)/2}\), with terms \(s^{(\ell-2)/2}\ln s\) for even \(\ell\). The interior terms
cancel in \(T_n\), since the cover is flat with \(n\) times the volume, and the torus changes \(T_n\) by an
exponentially small amount. Hence
\[
  T_n(s)=C_0\,s^{-1}+G_0\,s^{-1}\ln s+C_1\,s^{-1/2}+O(\lvert\ln s\rvert).
\]

\emph{Coefficients.} A dilation by \(\lambda\) carries the cover of \(\Sigma\) to that of \(\lambda\Sigma\) and \(s\) to
\(\lambda^2s\). The only datum of dimension zero at \(y\in\Sigma\) is the metric, and the frozen model there is the cone
of angle \(2\pi n\) times the tangent plane, whose relative trace per unit area is
\(\tfrac1{12}(\tfrac1n-n)/(4\pi s)\), the flat-cone term of the paragraph on the replica cone
coefficient. Hence \(C_0=\tfrac1{12}(\tfrac1n-n)A_G(\Sigma)/4\pi\), and \(G_0=0\), since \(C_0\) and \(G_0\), integrals of data
of dimension zero, both scale as the area, while \(\ln s\) shifts by \(2\ln\lambda\). The only datum of dimension one is \(K\), and \(C_1\) is the term
linear in \(K\), the first-order term of the parametrix about the frozen model. In the coordinates above the Laplacian
is that of the frozen model plus \(-\operatorname{tr}K\,\partial_{u^2}\) and \(2u^2K^{ab}\partial_a\partial_b\), and the
measure carries the factor \(1-u^2\operatorname{tr}K\), up to data of dimension at least two. All of these are odd
under \(u\mapsto-u\), which lifts to the rotation by \(\pi\) of the cone, an isometry of the frozen model for every
\(n\), so their first-order contribution vanishes and \(C_1=0\):
\[
  T_n(s)=\frac1{12}\Bigl(\frac1n-n\Bigr)\frac{A_G(\partial D)}{4\pi s}+O(\lvert\ln s\rvert).
\]
The data of order \(s^0\) are quadratic in \(K\), the intrinsic curvature \((\operatorname{tr}K)^2-\operatorname{tr}K^2\)
of \(\Sigma\) among them, and their coefficients are not computed here. On the cover of \(\mathbb R^3\) branched along
a circle, reduced by its rotation symmetry to modes in a plane through the axis, a finite-element evaluation gives a
relative trace whose deviation from the value for a straight line with the same mode sum is of relative order \(s\),
with no term of order \(s^0\) from the curvature. At the constant block the local expansion assumed in the paragraph
on locality of the \(\LUV^2\) term for bounded regions of the slice is therefore derived through the order
\(s^{-1/2}\) for every smooth bounded \(D\), and of the hypotheses under which the preceding paragraph gives the
\(\LUV^2\) term of the replica entropy of \(\mathcal A^J_D\), only the proper-time limits remain.

\emph{Kinked doubled data.} At first order about the constant block the doubled data need not be smooth across
\(\Pi\). Write the doubled metric in coordinates normal to \(\Pi\) as \(G_{ij}+2\lvert u^1\rvert k_{ij}\) up to terms
of order \((u^1)^2\), with \(i,j\) along \(\Pi\), so that \(k\) is minus the extrinsic curvature of \(\Pi\) in \(H_-\)
for the normal pointing into \(H_+\), the extrinsic curvature being half the normal derivative of the induced metric,
and let \(\kappa_\sigma\) be the coefficient of \(\lvert u^1\rvert\) in \(\sigma=\ln(\rho/\sqrt G)\). Both vanish when
the coefficient data are invariant under \(P\). The first-order change of the relative trace is computed on the cone
of angle \(2\pi n\), whose relative heat kernel has the diagonal moments
\[
  m_p(n)=-\frac{\Gamma(1+p/2)}{4\pi}\int_0^\infty
  \frac{\sin(\pi/n)\,\cosh^{-2-p}(t/2)}{\cosh(t/n)-\cos(\pi/n)}\,\mathrm dt ,
\]
with \(m_0=\tfrac1{12}(\tfrac1n-n)\), and \(m_1=-1/(6\sqrt\pi)\), \(m_{-1}=-1/(2\sqrt\pi)\) at \(n=2\). Its term in
\(s^{-1/2}\) is
\[
  \frac{s^{-1/2}}{4\pi^2}\int_{\partial D}\bigl(-m_{-1}\kappa_\sigma+(2m_1-m_{-1})\operatorname{tr}k_\parallel
  -2m_1k_{\nu\nu}\bigr)\,\mathrm dA_G ,
\]
with \(k_\parallel\) the restriction of \(k\) to the tangent planes of \(\partial D\) and \(k_{\nu\nu}=k(\nu,\nu)\). The
scalar and ghost operators have this form, and the connection operator has the same principal part, a traceless
first-order fibre connection and \(\operatorname{tr}E_v=4E_s\) at first order, so each component carries the same
term. A finite-element evaluation on the cover of a disc at \(n=2\) agrees with these coefficients within the
lattice error. With constant proper-time limits and the continuation used for the commutative cone, for which
\(\partial_nm_p(1)=-\tfrac14\Gamma(1+p/2)\int_0^\infty\cosh^{-4-p}t\,\mathrm dt\),
\[
  S_D\big|_{\LUV}=-\frac1{256\sqrt\pi}\sum_sw_s\operatorname{tr}\mathbb I_s\,\Lambda_{\mathrm{UV},s}
  \int_{\partial D}\bigl(4\kappa_\sigma+\operatorname{tr}k_\parallel+3k_{\nu\nu}\bigr)\,\mathrm dA_G .
\]
For a ball of radius \(\ell\) about \(p\in\Pi\) this is
\[
  -\frac{\sqrt\pi}{16}\,\ell^2\sum_sw_s\operatorname{tr}\mathbb I_s\,\Lambda_{\mathrm{UV},s}
  \Bigl(\kappa_\sigma+\frac5{12}\operatorname{tr}k\Bigr)(p)+O(\ell^4),
\]
of lower order in \(\ell\) than the area change of the paragraph on small balls. Since \(\sqrt G=\rho^2\),
\(\sigma=-\ln\rho\) and \(\kappa_\sigma=0\) on the directions with \(\delta\rho=0\), where \(\operatorname{tr}k\) is
minus the first-order mean curvature of \(\Pi\). On the polynomial directions of degree at most three with
\(\delta\rho=0\) and \(\mathfrak J_{(1)}=0\) that mean curvature does not vanish identically on \(\Pi\), and it vanishes
when the coefficient data are invariant under \(P\) (exact arithmetic). Along such directions the order-\(\LUV\) term of
the replica entropy of small balls, for the readings of the paragraph on locality of the \(\LUV^2\) term with the
doubled data of one half-space, is therefore stationary at fixed volume only where the first-order mean curvature of
\(\Pi\) vanishes; the linearised tree-level equation does not imply it. The term changes sign when \(H_-\) is replaced
by \(H_+\), so it is absent from the mean over the two states. At first order this mean is also the replica of the
transition matrix of \(\Psi_-\) and \(\Psi_+\) of that paragraph: its data differ from the mean by a part that is
odd under \(P\) and smooth across \(\Pi\), whose first-order contribution vanishes since \(P\) lifts to an isometry
of the cover at the constant block.

These statements are for the constant block, the Gaussian order, one loop, the bosonic sectors with \(n_D=0\),
\(\alpha=1\), smooth closed \(\partial D\), integer \(n\) with the continuation used for the commutative cone, and,
for the kinked data, first order about the constant block. The existence of the expansion is taken
from~\cite{MazzeoVertman2012}; the values of \(C_0\), \(G_0\) and \(C_1\), and the reduction of the term in
\(s^{-1/2}\) of the kinked data to the cone, use the localisation of the trace at \(\partial D\) and the parametrix
about the frozen model at zeroth and first order. They do not compute the coefficients of order \(s^0\), the
order-\(\LUV\) term beyond first order, Dirac fields, nonconstant backgrounds or Moyal corrections, and they do not
derive the proper-time limits or the value of the coefficient, which depends on Problem~F. The region is a region of
the joint spectrum of the \(J_\mu\) of the preceding paragraph; its identification with a diamond of
Assumption~\ref{ass:EE} uses Assumption~\ref{ass:emergent-op}, and the reading of \(\Pi\) as a time slice uses
Assumption~\ref{ass:lorentzian}. They do not identify this replica entropy with the entropy of
Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

### E2: `chapters/appH-microscopic-proofs.tex`, FU-1 re-tier (replace once, PRE L3948, count 1)

Old (153 B, sha1 747a9571d206c163b2741045a7caf04c55ea1390):
```latex
The relative heat trace is then a sum of terms \(s^{k-1}\) times integrals over \(\Sigma\) of local invariants of dimension \(2k\)~\cite{Solodukhin2011}.
```
New (482 B, sha1 0531c420711912ddd36075a9b085e3426ab431c3); snippet (c) applied:
```latex
Assume that the relative heat trace is then a sum of terms \(s^{k-1}\) times integrals over \(\Sigma\) of local invariants of dimension \(2k\), the structure recorded in~\cite{Solodukhin2011} for smooth data; this is the smooth-data case of the local expansion assumed in the paragraph on locality of the \(\LUV^2\) term for bounded regions of the slice, derived at the constant block through the order \(s^{-1/2}\) in the paragraph on the relative heat trace at the constant block.
```
The rest of that paragraph is kept.

### E3: `bib/namcg.bib`, append (unchanged from r1; accepted)

- **Entry.** `bib-insert-r1-crlf.bib` (sha1 bc3e87c4ab468701cd6821d657f971ea6a94ae87, 358 B), key MazzeoVertman2012.
  It is appended after a CRLF.
- **citecheck (r2 re-run):** `MazzeoVertman2012 VERIFIED doi ok; arxiv ok`.

```bibtex
@article{MazzeoVertman2012,
  author  = {Mazzeo, Rafe and Vertman, Boris},
  title   = {Analytic Torsion on Manifolds with Edges},
  journal = {Advances in Mathematics},
  volume  = {231},
  number  = {2},
  pages   = {1000--1040},
  year    = {2012},
  doi     = {10.1016/j.aim.2012.05.008},
  eprint  = {1103.0448},
  archivePrefix = {arXiv}
}
```

### Stale passages elsewhere (not edited; unchanged from r1)

- **L2843-2847 and L4142ff.** These are scoped to their class, so no edit is needed.
- **L3466 (FU-3).** Flagged for a later package, not edited.

## r1 -> r2 diff table

| Change | Location | Finding |
|---|---|---|
| "…replica entropy of small balls **is therefore stationary**" → "…of small balls, **for the readings of the paragraph on locality of the \(\LUV^2\) term with the doubled data of one half-space,** is therefore stationary" | E1, kinked-data paragraph | F1 (a), verbatim |
| New sentence "At first order this mean is also the replica of the transition matrix of \(\Psi_-\) and \(\Psi_+\) …" after "…absent from the mean over the two states." | E1, same paragraph | F1 (a′), optional, included verbatim |
| Scope sentence "…from~\cite{MazzeoVertman2012}, and \(C_1=0\) uses the first-order term of the parametrix about the frozen model." → snippet (b) | E1, final paragraph | F2 (b), verbatim |
| ", the extrinsic curvature being half the normal derivative of the induced metric" inserted after "for the normal pointing into \(H_+\)" | E1, kinked-data paragraph | F4 (d), verbatim |
| "this is the local expansion assumed in" → "this is the smooth-data case of the local expansion assumed in" | E2 NEW | F3 (c), verbatim |
| Line reflow of the kinked-data paragraph (up to the first display) and of the scope paragraph | E1 | none (source layout only; no word changes beyond the rows above; see `diff payload_src_r1.tex payload_src_r2.tex`) |
| §3(b) MV attribution corrected (R2.1); claim 4 reclassified | proposal prose | F5 |
| K is the second fundamental form only within this paragraph; no action | none | F6 (record only) |
| Milestone section: M2 recorded (gatekeeper's assignment) | proposal | review verdict |
| Fork list re-ranked; (h1) first, with H_loc for first-order-perturbed smooth data as the next positive target | proposal | review "Ranked relaxations" |
| New r2 artifacts; r1 artifacts untouched | folder | regeneration |

INS grows by 677 B (8,913 → 9,590 B) and E2 NEW by 24 B (458 → 482 B), so POST grows by 701 B
(1,469,939 → 1,470,640 B).

## Verification scripts

All are in `proposals/259-b-hloc-constant-block/`. The r1 scripts and outputs are unchanged and still valid, because
the mathematics is unchanged (r1 table). New in r2:

| Command | Checks | Expected invariant output |
|---|---|---|
| `python proposals/259-b-hloc-constant-block/gen_payload_259_r2.py` (repo root) | PRE pins; anchor and FU-1 counts; kit guards E1 and E2; extra guards (backslash survival, decimals, NEED, FORBID, env, doubled backslash); **r2 guards:** the snippet (a)/(a′)/(b)/(d) phrases must occur exactly once (whitespace-normalised), the r1 unscoped and r1 scope wordings must be absent, and E2 must contain the (c) wording and not the r1 wording; independent POST by slicing | `payload guards: CLEAN` ×2; `extra guards: CLEAN`; 58 FIRED, 0 DEAD; `POST recomputed independently by slicing: equal`; counts 17/11/11/11 |
| `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/259-b-hloc-constant-block/appH-spliced-r2.tex bib/namcg.bib=proposals/259-b-hloc-constant-block/namcg-spliced-r2.bib` | compile certificate | `CERT PASS` (see below) |
| `python scripts/citecheck.py proposals/259-b-hloc-constant-block/namcg-spliced-r2.bib MazzeoVertman2012` | bib record | `MazzeoVertman2012 VERIFIED doi ok; arxiv ok` |
| `python check_quoted_259_r2.py` (proposal folder) | every payload closed form recomputed numerically against payload_src_r2.tex; quoted tokens found in the .out files; CTRL1-3 | `QUOTE-CHECK ALL OK`; CTRL1/2/3 FIRED |
| `python scripts/payload_kit.py selftest` | kit | `SELFTEST PASS (23 positive controls fired …)` |

**Generator output (`gen_output_r2.txt`):**
- *PRE.*
  - appH `d7bb58c25fa587bd7c9a46f5735d19cff76e58ee 1460721 B`; bib `512f1c1d1c5cf7470142920e3db3db9e0f2f9619 43314 B`.
  - The anchor is unique at PRE L3015, preceded by the item-258 paragraph (PRE L2912).
  - The FU-1 sentence is unique at PRE L3948.
- *Guards and controls.*
  - 6 BCTRL, 23 kit E1 CTRL and 20 kit E2 CTRL, all FIRED.
  - XCTRL: fu1-r1-wording, backslash-survival, quoted-decimals, missing, forbidden, env-balance, doubled-backslash,
    r2need and r2forbid, all FIRED.
  - Total 58 FIRED, 0 DEAD.
- *INS.* `954b1e500e191e70a82f5a111e970f8da3f23eb8 9590 B CRLF=111`. The payload sits at POST L3015-3125, and the
  anchor at POST L3126.
- *E2.* OLD 153 B (747a9571…) -> NEW 482 B (0531c420…), +329 B, at POST L4059.
- *Kit intermediate line.* The kit's splice_report "PRE b4b1625b… 1461050 B" is the intermediate tree after E2, not
  the live PRE.
- *APPH POST.* `dbfa6d127e668d5bc656860e80401b7c79dd1d72 1470640 B`.
  - Arithmetic: 1,460,721 + 9,590 - 153 + 482 = 1,470,640.
  - Recomputed independently by a separate inline script that slices PRE and parses FU1_OLD/NEW from the generator
    source: same sha1, 0 bare LF.
- *BIB POST.* `184f5bf78fc2629cce5652ed874ceb6d59ee7423 43674 B` (= 43,314 + 2 + 358).
  - Recomputed independently as PRE + CRLF + entry: same sha1, 0 bare LF.
  - Identical to the r1 bib POST.

**Certificate (`cert_259_r2_output.txt`):**
- Inputs: `dbfa6d12… appH (1470640 B)` and `184f5bf7… bib (43674 B)`.
- Run: pdflatex; bibtex; pdflatex; pdflatex, with `rc=[0, 0, 0, 0]`.
- References: 0 undefined citations, 0 undefined references, 0 multiply defined; bibtex Warning 0.
- Margins: `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`.
- Output: 609 pages.
- Throwaway repo: git diff --check rc=0, and the control FIRED. Scratch trees were removed.
- `CERT PASS`.

**Hashes of the r2 scripts:**
- gen_payload_259_r2.py: 16a28d747e10f6c999d344a0c90451355af0adb7.
- check_quoted_259_r2.py: fbc8ea895d6eb8caeae1ff3d385b927e78bc35df.
- The r1 gen_payload_259.py is unchanged at 875404dc052331cf8167ddc63445ab3465e31c03.

## Decisions Taken

- **D6: include (a′).** The gatekeeper made it optional.
  - *Reason.* It is the positive-aimed half of F1. It records, inside the manuscript, that the third reading of item
    257's rho_D is free of the order-Λ_UV obstruction at first order. That keeps the Λ_UV-stationarity route open in
    the place where a later derivation would pick it up (fork 1).
  - *Wording.* As the gatekeeper gave it. I re-derived the argument (R2.2), and the SMO control covers it numerically.
  - *Rejected alternative.* Omitting it. That would leave the bounded no-go as the only manuscript record of this
    term, against the 2026-10-15 directive that a no-go is a fork.
- **D7: apply (a)-(d) verbatim.** I found no error in them; I checked the (d) sign in R2.3. Lines were reflowed in
  the source only.
- **D8: re-rank the fork list to the gatekeeper's order.** h1 comes first, and the named next positive target is
  H_loc for first-order-perturbed smooth data.
  - *Change from r1.* r1 had the slice choice (h6) first.
  - *Reason.* h1 is already half-established in the payload. h6 needs a new curved-slice algebra before it can give
    any data.
- **Earlier decisions.** D1-D5 of r1 stand. D1 is now read with the F5 correction: MV provide existence and
  exponents only.

## Milestone assessment

**M2, as assigned by the gatekeeper.** I record it here, superseding r1's "routine".
- *What M2 records.* A bounded closure of the single-state doubled-reading route at order Λ_UV. Items 256-258 left
  open the route in which small-ball fixed-volume stationarity of the doubled-rho_D replica entropy follows from the
  linearised tree-level equation. On J_(1) = 0 the Λ_UV² term vanishes, but the order-Λ_UV term computed here does
  not vanish wherever H_Pi^(1)(p) ≠ 0. That route is therefore closed within its class (R2.5) for readings R1 and R2.
- *Where the route stays open.* It stays open through R3 and the mean (sentence a′), and through the relaxations of
  R2.5.
- *Not M1.* H_Λ, the ass:EE identification and the E and F gates remain.
- *Not M3.* No integrated sentence is falsified; the gatekeeper checked L2774-2793, L2857-2861, L2894-2910, L2645-2692,
  L2947-2958 and L4142ff.
- *Not a breakthrough candidate.*

## Status-label recommendation

The critical-path set from Chapter 17 and the ledger is A, B, C, D1, E, F, G-derived, N. The only affected problem is
B, which stays **OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL**. No change is recommended.

## Author decision needed

None.

## Remaining open step

- **H_loc.**
  - The s^0 coefficients b_1(n) and b_2(n), and the absence of G_2.
  - H_loc for nonconstant or first-order-perturbed smooth data. This is the next derivation-grade target: a weighted
    Laplace-type edge expansion, or the Duhamel localisation used here.
  - A uniform remainder bound for the first-order parametrix step.
- **Problem B on this route.**
  - H_Λ: the proper-time limits from the matrix algebra (F/N-gated).
  - State selection: the vacuum selects R3 or the mean, or the entropy of ass:EE is identified with that replica
    quantity (fork 1). The alternatives are the slice selection of fork 3 or the Lorentzian reading of fork 2
    (E-gated).
  - The identification with ass:EE (E-gated).
  - Nonconstant Θ for the Jordan cut.
  - Then the fixed-volume tensor-block stationarity itself.

## Special instructions for the gatekeeper

- **Re-verify the r1 -> r2 deltas only.**
  - `diff payload_src_r1.tex payload_src_r2.tex` must show exactly the rows of the diff table, plus reflow.
  - Snippets (a), (a′), (b), (c) and (d) are applied verbatim. The generator's r2 guards enforce this with positive
    controls.
- **Must not be asserted:**
  - that (a′) makes R3 an entropy, or that the vacuum selects it;
  - that MV give locality of the coefficients;
  - that the obstruction applies to R3 or to the mean;
  - anything beyond first order or off the constant block.
- **Re-check:**
  - the sign convention in R2.3;
  - the P-odd decomposition f - m = (f - P^*f)/2 in R2.2;
  - INS, the E2 bytes, both POST hashes and the certificate.
- **Integrator instructions (unchanged in form).**
  - Insert `payload_r2_crlf.tex` before the unique anchor.
  - Apply the E2 replace-once with the r2 NEW sentence.
  - Append `bib-insert-r1-crlf.bib` after a CRLF.
  - Pin appH POST `dbfa6d127e668d5bc656860e80401b7c79dd1d72` (1,470,640 B) and bib POST
    `184f5bf78fc2629cce5652ed874ceb6d59ee7423` (43,674 B), then run `build_check.py`.
