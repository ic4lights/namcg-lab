# Proposal 215-b-mixed-logorder-sigma-functional, round 1

## Result

I computed the complete first-order logarithmic-order Sigma functional along the item-211 directions. These are the exact Poisson, closed, fixed-volume (delta rho = 0), mixed-component directions omega_t = omega-bar + t d varpi about radial block backgrounds. The result covers the three recorded replicas (periodic, completed, fixed-state). It is exact within the item-165/207/211 class, with two stated hypotheses. With

- A = F'(0) F(0)^-3 Int delta a,
- Y = F(0)^-2 Int b Delta_perp delta omega_34 (the d-term identified by item 211),
- Z = Int R_Sigma delta a (the kappa_X datum),

the functionals are:

- 24 pi Int D[sigma_per] = (4/5) N_tot A - (3/10) N_tot Y + (6 - N_s)/8 Z
- 24 pi Int D[sigma_cmp] = (16 kappa_X - (6/5) N_tot) A + (2 kappa_X - N_tot/20) Y - (6 - N_s)/16 Z
- 24 pi Int D[sigma_fs] = (4/5) N_tot A - ((3/10) N_tot + 2 n_D) Y + (6 - N_s)/8 Z

The two dispatched questions are answered as follows.

1. **What delta a multiplies, and the intrinsic-curvature term.**
   - delta a = delta sqrt(G_Sigma). The Euler density of Sigma enters with unit weight. Its first-order datum is pointwise the total derivative -Delta_par(delta a/b^2), so it has zero integrated datum and cannot combine with -kappa_X Z. This is exact; SME Route 3 is confirmed and sharpened.
   - The kappa_X datum Z is the first variation of Int sqrt(G_Sigma) X. On the background that integral equals (1/2) Int |d ln sqrt G_Sigma|^2 (flat sum, matrix chart), a Liouville-type functional rather than the Euler term.
   - In every replica Z combines only with the tangential part of N_tot E_s. Its coefficient is proportional to (6 - N_s) for every n_D, so at N_s = 6 the kappa_X datum cancels in the complete functional.
   - **Positive identity.** At the IKKT bosonic content N_s = 6, the first-order log functional along every closed fixed-volume direction of the class involves only the metric data A and Y.
2. **Whether the d-term cancels against edge, extrinsic-curvature or holonomy terms.**
   - The following carry no Y:
     - the Gauss-law edge density -R_Sigma/24pi;
     - the weighted edge density with any rho-dependent weight (both have zero integrated datum, because the induced metric stays conformally flat and rho is fixed);
     - extrinsic-curvature terms (quadratic, so second order);
     - the Kabat-type contact -(R_Sigma - R_ii)/24pi, which gives -16A/24pi.
   - Y is carried only by R_G, by R_ijij through W, and by tau_Omega. Here D[tau_Omega] = -D[R_ijij], so the holonomy term tracks the normal-plane curvature.
   - The Y coefficient vanishes:
     - in the periodic replica, only for N_tot = 0;
     - in the completed replica, only for N_tot = 40 kappa_X;
     - in the fixed-state replica, for no content with N_s, n_D >= 0.
   - **At (6,2):**
     - The periodic and completed functionals vanish identically.
     - The fixed-state functional is exactly -4Y/24pi, with pointwise density 2 F(0)^-2 (d_4 d_3 b - d_3 d_4 b - b Delta_perp delta omega_34)/24pi. It has no delta-a term: A and Z cancel, so the d-term is the entire first-order log response of the fixed-state replica, and it is nonzero on item 211's fixed-area direction.
     - The difference 24pi(sigma_cmp - sigma_fs) = tau_Omega - (3/2) abar_1^bos removes it exactly. Each of the two contacts carries half of the d-term (+2Y), with opposite area parts (+16A and -16A).

**What is not established:**
- stationarity of S_D;
- the induced-action (Wald-type) side of these data;
- which replica the matrix state selects;
- the connection-sector reduced density matrix along P-breaking directions (this is hypothesis 1);
- second order in t, non-radial backgrounds, Moyal corrections, the Lorentzian section and the emergent metric.

Everything stays conditional on Assumption dictionary and Assumption emergent-op. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

- **Problem:** B (replica Ward identity / entanglement equilibrium).
- **Ledger label (appH L2202-2205, verbatim):** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17:**
  - L121-137 states "CRITICAL PATH; OPEN".
  - The completion item at L707-710 reads: "Problem~B is a lemma: Assumption EE is no longer an assumption, fixed-volume variations include the non-conformal tensor block, and the derivation does not invoke Assumption dictionary".
  - Order of work, L665-666: "derive the fixed-volume tensor-block stationarity from the microscopic action".
  - L673-676: B is DERIVED only after A if it still uses Assumption dictionary.
- **Critical-path set** (re-derived from the ch17 completion list L690-735): A, B, C, D1, E, F, G-derived, N. This matches the dispatch; no discrepancy.
- **Original target (Missing step, appH L2225-2234):** derive delta S_D = 0 for the allowed fixed-volume variations from the microscopic dynamics, and establish the area contribution and its relation to the emergent metric.
- **Frontier edge:** B.nonblock-h2-mixed-logorder-sigma-functional, which is avenue 1 of review 211-r2.
- **Dependencies:**
  - Uses Assumption dictionary (the wedge is a chart region) and Assumption emergent-op (its identification with emergent spacetime).
  - Uses the recorded replica densities of the content-dependence paragraph (L2414-2431), which rely on Equation (70) of Solodukhin2011 and on the Dirac weights recorded there.
- **Classification:** PROGRAMME-CONDITIONAL. Nothing is DERIVED for Problem B.

## Source reading

Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT, which is treated as no evidence on this dirty tree, so I re-hashed the live appH: 36c529d7…, 1,299,457 B, matching the dispatch PRE. Nothing was unreadable.

**Read in full:**
- appH:
  - Problem B ledger label and Missing step: L2199-2235.
  - Paragraphs relied on:
    - L2396-2404: cone log coefficient at (6,2), the 24 pi sigma_log formula.
    - L2405-2412: contact terms (Kabat contact, the weighted DW edge density, tau_Omega, tr_V(J Omega^v) = tau_Omega).
    - L2414-2431: content dependence (sigma_per, sigma_cmp, sigma_fs, abar_1, the contact identity).
    - L2433-2438: entropy assigned to the bundle curvature (the sampled relation for tau_Omega).
    - L2690-2697: rotation-covariant directions (the P caveat).
    - L2712-2723: DtN.
    - L2725-2750: the Gauss-law edge sector.
    - L2752-2759: the edge integral.
    - L2761-2766: item 165.
    - L2768-2814: item 207.
    - L2816-2855: item 211.
    - L2856: the anchor.
  - Presentation A, Poisson limit (L4939-5103): operators, B_sigma, sqrt G tr(R/6 - E) and X with eta-contraction.
- ch17: L121-137, L640-735.
- Ledger: ## 211 (## 165 and ## 207 via the 211 entry and review). Review 211-r2 in full.
- Reviews 165-r2 and 207-r2: Verdict, Scope and Open-avenues sections. Avenue 2 of 207-r2 (the complete log-order functional along the constant-Q block-diagonal path) is a special case of the formulas here. That path is closed with delta rho = 0 and has no mixed components, so d_gamma = 0 and lpw = 0. On it delta a/b^2 = -2Q(0) is constant on Sigma, so tang = 0 and L = 0 pointwise and only the A-type density survives.
- SME scout 20261213-1751, Route 3 (leads only; none is cited in the payload).

**Labels** (`scripts/label_index.py`):
- ass:dictionary is at ch03:346.
- ass:emergent-op and ass:EE are defined: the kit's label check passed against the 598 chapter labels.

**Scan exemption:** insert-only paragraph, with no definition, assumption, scope or status passage edited, so no full scan is required.

## Research and reasoning

### Setting and notation

**Background:**
- Omega-bar_12 = -F(r^2), omega-bar_34 = -b(x3,x4), so Theta^12 = 1/F, Theta^34 = 1/b and rho = Fb.
- G_mn = sum_A omega_mA omega_nA (Euclidean), so G = F^2 delta_perp + b^2 delta_par, a product of two conformally flat 2D metrics.
- Sigma = {x1 = x2 = 0} is totally geodesic.

**Direction:**
- omega_t = omega-bar + t d varpi, with delta omega closed, Poisson for all t.
- delta rho = 0 is equivalent to b delta omega_12 + F delta omega_34 = 0.

**Notation:**
- D[Q] = d/dt [sqrt(G_Sigma) Q] at t = 0.
- delta a = -2 b delta omega_34.
- d_gamma = sum_i d_i delta omega_{i gamma}; Jt := d_4 d_3 b - d_3 d_4 b; lpw := Delta_perp delta omega_34.
- L := Delta_par(delta a/b^2); tang := dlnb . d(delta a/b^2).

### Step 1: the first-order metric (derivation)

Components of delta G = delta omega^T omega-bar + omega-bar^T delta omega:
- delta G_ij = -2F delta omega_12 delta_ij.
- delta G_ab = -2b delta omega_34 delta_ab, and delta G_34 = 0.
- Mixed:
  - h_13 = -b dw14 + F dw23;
  - h_14 = b dw13 + F dw24;
  - h_23 = -b dw24 - F dw13;
  - h_24 = b dw23 - F dw14.

With delta rho = 0 and phi = dw34/b, the diagonal part is 2 phi (G_perp - G_par), which is traceless. So the induced metric on Sigma stays conformal at first order (checked in V4). Extrinsic curvature is O(t): Gamma^i_ab != 0 at first order (V4).

### Step 2: D[R_G] (derivation)

Since the trace of h vanishes, delta R = -Rbar^{mn} h_mn + nabla^m nabla^n h_mn. On the product:
- Rbar^{mn} h_mn = 2 phi (R_perp - R_par).
- The diagonal part gives 2(Box_perp - Box_par) phi, because G_perp - G_par is parallel.
- The mixed part gives 2 F^-2 b^-2 d_i d_gamma h_{i gamma}, using the 2D conformal divergences on each factor and radial F (d_i F = 0 at r = 0).

Closedness, (d delta omega)_{12 gamma} = 0, gives d_1 dw_{2gamma} - d_2 dw_{1gamma} = -d_gamma dw12. From this:
- d_i h_{i3} = -b d_4 - F d_3 dw12 and d_i h_{i4} = b d_3 - F d_4 dw12.
- Hence d_gamma d_i h_{i gamma} = -Jt - b(d_3 d_4 - d_4 d_3) - F Delta_par dw12, and with curl d = Delta_perp dw34 (item 211) this is -Jt - b lpw - F Delta_par dw12.

Multiplying by b^2 and adding delta a Rbar:
- The Delta_perp terms cancel: +2b lpw/F^2 from the diagonal part against -2b lpw/F^2 from the mixed part.
- The Delta_par terms combine to -2 Delta_par(phi + dw12/F) = 0, by delta rho = 0.

With R_perp = -8 F'(0)/F(0)^3 at r = 0 this leaves

    D[R_G] = -16 F'(0) F(0)^-3 delta a - 2 Jt / F(0)^2.

### Step 3: D[R_ijij] (derivation)

The normal block is (1 + 2 phi) F^2 delta_perp. On the product Gamma-bar^a_ij = 0 and Gamma-bar^i_jk = 0 at r = 0, so the first-order R_ijkl G^ik G^jl is the linearised 2D curvature of that block: delta R_perp = -2 phi R_perp - 2 F^-2 Delta_perp phi. The variations of the normal projector N contribute nothing at first order: delta N^{ab} = 0, and Rbar has no mixed components. Therefore

    D[R_ijij] = Rbar_perp delta a + b^2 delta R_perp = -16 F'(0) F(0)^-3 delta a - 2 b lpw / F(0)^2.

### Step 4: D[R_Sigma] and D[R_ii] (derivation)

- On Sigma, h = b^2 (1 - 2 phi) delta and sqrt h R_Sigma = -2 Delta_par ln(b sqrt(1 - 2 phi)). So D[R_Sigma] = 2 Delta_par phi = -L, a total derivative: the 2D Euler term is topological.
- The Gauss equation R_Sigma = R - 2 R_ii + R_ijij + (terms quadratic in k) gives D[R_ii] = (1/2)(D[R] + D[R_ijij] - D[R_Sigma]) = -16 F'F^-3 delta a - Jt/F^2 - b lpw/F^2 + L/2.
- The first-order Gauss identity (GC) is checked separately on every spanning sample.

### Step 5: tau_Omega (exact arithmetic, not derived analytically)

**Definition used.** The connection sector has D = nabla + omega, with omega_sigma = -(1/2) d ln rho + B_sigma and (B^sigma)^mu_nu = Theta^{rho sigma} d_rho Theta^{mu nu} (Presentation A). Then:
- Omega^v = dB + [B, B], since the ln rho part is Abelian and exact.
- tau_Omega = tr_V(J Omega^v_12), where Omega_12 = (1/2) Omega_st eps_N^st with eps_N the unit normal bivector, and J the unit rotation of the normal plane carried to the fibre by the isometry a^mu -> A_nu = a^mu omega_{mu nu}. This map is an isometry because |A|_G = |a|_eta.

**Orientation.** On the background Omega_12 = K_perp J (K_perp = R_perp/2). So tau = -R_ijij, which matches the recorded "tau_Omega^(1) = -R_ijij" and the cone delta Omega_delta = 2 pi (1 - n) J delta_Sigma.

**Result.** D[tau_Omega] = -D[R_ijij] at every one of the eight backgrounds, on spanning sets (see the verification).
- It is the same with J replaced by the fixed matrix-index rotation of the (1,2) plane (V3, and the first 3 samples at each background). The reason is that the first-order change of a unit generator J pairs with Omega-bar_12 proportional to J-bar through tr(delta J J-bar) = (1/2) delta tr J^2 = 0.
- It also agrees with the recorded sampled relation tau_Omega = R_Sigma - 2W + (a_1^v - X/2) at t^0 and at first order (V3).

**Classification.** Exact on V at each of the eight sampled backgrounds; not derived for all backgrounds.

### Step 6: integration and the replica functionals (exact algebra, coeff215.py)

**Integration identities** (compact support; recorded in the item-211 paragraph):
- Int L = 0.
- Int tang = Z/2.
- Int Jt = -Int b lpw.

**Item-211 data:**
- D[E_s] = -4 F'F^-3 delta a + tang/4 - Jt/(2F^2).
- D[X] = 2 tang.

**Integrated data:**
- Int D[R_G] = -16A + 2Y
- Int D[R_ii] = -16A
- Int D[R_ijij] = -16A - 2Y
- Int D[R_Sigma] = 0
- Int D[W] = -16A/3 - 4Y/3
- Int D[tau] = 16A + 2Y
- Int D[E_s] = -4A + Y/2 + Z/8
- Int D[X] = Z

**Densities.** Inserted into the recorded densities (units 1/24pi; R_ii - 2R_ijij in place of R_Sigma - 3W, equal at first order by (GC)):
- abar_1 = N_tot(R/6 - e) + kappa_X X.
- sigma_per = abar_1 - (N/30)(R_ii - 2R_ijij).
- sigma_cmp = -abar_1/2 + kappa_X tau - (N/30)(...).
- sigma_fs = sigma_cmp + (3/2) abar_1^bos - tau.

These give the three functionals in the Result.

**Cross-checks:**
- n_D = 0: fs = per coefficientwise.
- The recorded (6,2) density 4/3 R + 2R_ii - 2R_ijij + 2W - 12e + 3/2 X - tau integrates independently to -4Y.

### Step 7: independence of A, Y, Z (derivation, witnessed in V5)

**Construction.**
- Take varpi_4 = Int s dx^3 with s = psi + (1/2) r^2 chi, where psi and chi are functions on Sigma with compact support.
- Add the fixed-volume completion in varpi_2 (a multiple of x^1, vanishing at x^1 = 0). It leaves dw34 unchanged.
- Then delta a = -2 b psi and Delta_perp dw34 = 2 chi.

**Consequences.**
- Y is independent of A and Z.
- A and Z are independent when F'(0) != 0 and R_Sigma is not constant.
- Hence vanishing for all directions needs all three coefficients to vanish. In per and cmp that happens only at N_tot = kappa_X = 0, i.e. (6,2); in fs it never happens.

### Step 8: edge, extrinsic, Kabat (derivation)

**DW edge density.** -(4 pi)^-1 (R_Sigma/6 - (1/2) Delta ln w - (1/4)|grad ln w|^2) with w = w(rho) (L2408). Since h is conformally flat at first order:
- sqrt h Delta_h = Delta_flat and sqrt h |grad|_h^2 = |d|^2_flat;
- rho is fixed at first order (V4).

So its datum is -(4pi)^-1 D[R_Sigma]/6, a total derivative.

**Extrinsic terms.** Hypothesis 2 consists of a form argument plus the requirement that the Sigma-terms be local:
- A Sigma-invariant of dimension two linear in k would need a dimension-one normal vector built from (G, E, Omega); none exists.
- Quadratic terms have no first-order datum, since k-bar = 0.

**Kabat-type contact** -(R_Sigma - R_ii) (L2405): integrated -16A, with no Y.

### Literature

No citation is added. Solodukhin2011 (Equation (70)) and the Dirac weights enter only through the recorded densities of the content-dependence paragraph; I did not re-derive them here. SME Route 3 (Jacobson-Myers hep-th/9305016, Dong 1310.5713) was used as a lead only. I did not independently verify those papers, and they are not cited. The topological statement is proved directly in Step 4.

### Comparison with the original target

The target is delta S_D = 0 for fixed-volume tensor-block variations derived from the microscopic dynamics, together with the area term and its relation to the emergent metric. This package supplies one exact piece: the complete first-order log-order Sigma functional along genuinely tensor (mixed, nonconstant, delta rho = 0) directions in the conditional class. It does not establish stationarity, does not derive the replica, and does not relate the data to the emergent metric.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | delta G = 2 phi (G_perp - G_par) + mixed; h conformally flat on Sigma at first order; k = O(t) | established derivation (class) |
| C2 | D[R_G] = -16F'F^-3 delta a - 2Jt/F^2 | established derivation, verified on spanning sets at 8 backgrounds |
| C3 | D[R_ijij] = -16F'F^-3 delta a - 2 b lpw/F^2 | established derivation, verified likewise |
| C4 | D[R_Sigma] = -Delta_par(delta a/b^2) (Euler term topological); D[R_ii] via Gauss | established derivation, verified likewise |
| C5 | D[tau_Omega] = -D[R_ijij], independent of the unit J | exact arithmetic at 8 backgrounds on spanning sets; general-background form not derived (conjecture beyond them) |
| C6 | Integrated data and the three replica functionals (A, Y, Z coefficients) | conditional result (recorded replica densities, hypotheses 1-2, Dirac weights formal for n_D > 0) |
| C7 | Z coefficient proportional to (6 - N_s) in all replicas, every n_D; kappa_X datum = Liouville-type variation, not Euler | conditional result (C6) |
| C8 | Edge (DW, any w(rho)), extrinsic, Kabat carry no Y; Y only via R_G, R_ijij/W, tau | conditional (hypothesis 2 for extrinsic; recorded densities for edge/Kabat) |
| C9 | (6,2): per = cmp = 0 identically; fs = -4Y/24pi with pointwise density 2(Jt - b lpw)/(24 pi F^2); contacts split +-16A + 2Y | conditional result |
| C10 | A, Y, Z independent (psi, chi construction) | established derivation |
| H1 | Replica partition function = background integral on the cover along P-breaking directions | hypothesis (explicit; not established) |
| H2 | Log coefficient = integral of the recorded density + O(k^2) | hypothesis (form argument given) |
| - | Stationarity of S_D, induced-action side, replica selection, emergent metric | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`.

**Placement and splice:**
- Insert one paragraph, insert-only, directly after the item-211 paragraph. That paragraph ends "…do not derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL." at PRE L2854.
- The insertion goes before the unique two-line anchor (PRE L2856):

      \paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}
      The nearest published analogues compute entanglement

  The anchor occurs once; this is asserted in make215_r1.py.
- All existing text is kept, and no sentence is replaced.

**Closer:** "Problem~B remains open and PROGRAMME CONDITIONAL." appears once, at the end. The B closer count goes from 12 to 13.

**References:** `\ref{ass:dictionary}`, `\ref{ass:emergent-op}`, `\ref{ass:EE}`, all defined.

**Not added:** no label, no citation, no status label.

**Stale passages elsewhere:** none. The item-211 paragraph's sentence "These statements do not treat the other terms of the logarithmic coefficient" stays true of that paragraph and is supplemented, not contradicted.

The block below is the payload source byte for byte (LF). The INS is its CRLF form plus a trailing blank CRLF.

```latex
\paragraph{The first-order logarithmic \(\Sigma\)-functional along mixed-component directions (conditional; not closure).}
Keep the setting, the directions \(\omega_t=\bar\omega+t\,\mathrm d\varpi\) with \(\delta\rho=0\) and the notation \(\mathsf D\), \(\delta a\), \(d_\gamma\), \(\Delta_\perp\) of the preceding paragraph, and the replica densities \(\sigma_{\mathrm{per}}\), \(\sigma_{\mathrm{cmp}}\), \(\sigma_{\mathrm{fs}}\) of the paragraph on content dependence of the logarithmic comparison, written with \(R_{ii}-2R_{ijij}\) in place of \(R_\Sigma-3W\). Two hypotheses are added. Along directions that break the reflection of the slice, the replica partition function is taken to be the integral over the background on the cover, which the preceding paragraph does not establish. The logarithmic coefficient of each replica is the integral over \(\Sigma\) of its recorded density plus terms at least quadratic in the extrinsic curvature of \(\Sigma\); a term linear in it would need a normal vector of dimension one built from the metric, the endomorphism and the bundle curvature, and these supply none. Write \(\Delta_\parallel=\partial_3^2+\partial_4^2\) and, for \(\delta a\) and \(d_\gamma\) with compact support in \(\Sigma\),
\[
  \mathsf A=\frac{F'(0)}{F(0)^3}\int_\Sigma\delta a\,\mathrm d^2x,\qquad
  \mathsf Y=\frac{1}{F(0)^2}\int_\Sigma b\,\Delta_\perp\delta\omega_{34}\,\mathrm d^2x,\qquad
  \mathsf Z=\int_\Sigma R_\Sigma\,\delta a\,\mathrm d^2x .
\]

\emph{Metric and holonomy data.} With \(\delta\rho=0\) the first-order metric is \(\delta G=2\phi\,(G_\perp-G_\parallel)\) plus mixed components, where \(\phi=\delta\omega_{34}/b\) and \(G_\perp\), \(G_\parallel\) are the blocks of the background along \((x^1,x^2)\) and \((x^3,x^4)\). The induced metric on \(\Sigma\) therefore stays conformal to \(b^2\delta\), and \(\Sigma\), totally geodesic on the background, acquires extrinsic curvature of first order. In \(\delta R=-R^{\mu\nu}\delta G_{\mu\nu}+\nabla^\mu\nabla^\nu\delta G_{\mu\nu}\) the Laplacians of \(\phi\) cancel against those of the mixed components by \(\delta\rho=0\) and closedness, and the normal block is rescaled by \(1+2\phi\). Hence
\[
  \begin{aligned}
  \mathsf D[R_G]&=-16\,\frac{F'(0)}{F(0)^3}\,\delta a-2\,\frac{d_4\,\partial_3b-d_3\,\partial_4b}{F(0)^2},\\
  \mathsf D[R_{ijij}]&=-16\,\frac{F'(0)}{F(0)^3}\,\delta a-2\,\frac{b\,\Delta_\perp\delta\omega_{34}}{F(0)^2},
  \end{aligned}
\]
\(\mathsf D[R_\Sigma]=-\Delta_\parallel(\delta a/b^2)\), and \(\mathsf D[R_{ii}]\) follows from the Gauss equation, whose extrinsic terms are quadratic. For the normal-plane curvature of the connection sector, \(\tau_\Omega=\operatorname{tr}_V(\mathcal J\Omega^v_{12})\) with \(\mathcal J\) the rotation of the normal plane carried to the fibre by \(a^\mu\mapsto a^\mu\omega_{\mu\nu}\), exact arithmetic at the backgrounds stated below gives \(\mathsf D[\tau_\Omega]=-\mathsf D[R_{ijij}]\); the fixed rotation of the matrix index gives the same datum, and the value agrees with the sampled relation for \(\tau_\Omega\) recorded in the paragraph on the entropy assigned to the bundle curvature. With the data of the preceding paragraph,
\[
  \begin{aligned}
  &\textstyle\int\mathsf D[R_G]=-16\mathsf A+2\mathsf Y,\quad \int\mathsf D[R_{ii}]=-16\mathsf A,\quad \int\mathsf D[R_{ijij}]=-16\mathsf A-2\mathsf Y,\\
  &\textstyle\int\mathsf D[\tau_\Omega]=16\mathsf A+2\mathsf Y,\quad \int\mathsf D[R_\Sigma]=0,\quad \int\mathsf D[E_s]=-4\mathsf A+\tfrac12\mathsf Y+\tfrac18\mathsf Z,\quad \int\mathsf D[X]=\mathsf Z,
  \end{aligned}
\]
all integrals over \(\Sigma\). Since \(R_{ijij}=-8F'(0)F(0)^{-3}\) on \(\Sigma\), \(\mathsf A=-\tfrac18\int_\Sigma R_{ijij}\,\delta a\,\mathrm d^2x\), and \(\mathsf Y\) is half the integral of \(R_{ijij}\,\delta a-\sqrt{G_\Sigma}\,\delta R_{ijij}\), the part of the change of the normal-plane curvature not carried by the area variation. The three are independent: \(\delta\omega_{34}=\psi+\tfrac12r^2\chi\), with \(\psi\), \(\chi\) of compact support on \(\Sigma\), obtained from \(\varpi_4\) and a term of \(\varpi_2\) that vanishes at \(x^1=0\) and restores \(\delta\rho=0\), has \(\delta a=-2b\psi\) and \(\Delta_\perp\delta\omega_{34}=2\chi\); so \(\mathsf Y\) is independent of the other two, and \(\mathsf A\), \(\mathsf Z\) are independent when \(F'(0)\neq0\) and \(R_\Sigma\) is not constant.

\emph{The three replicas.} With \(N_{\mathrm{tot}}\) and \(\kappa_X\) as before,
\[
  \begin{aligned}
  24\pi\textstyle\int\mathsf D[\sigma_{\mathrm{per}}]&=\tfrac45N_{\mathrm{tot}}\,\mathsf A-\tfrac3{10}N_{\mathrm{tot}}\,\mathsf Y+\tfrac18(6-N_s)\,\mathsf Z,\\
  24\pi\textstyle\int\mathsf D[\sigma_{\mathrm{cmp}}]&=\bigl(16\kappa_X-\tfrac65N_{\mathrm{tot}}\bigr)\mathsf A+\bigl(2\kappa_X-\tfrac1{20}N_{\mathrm{tot}}\bigr)\mathsf Y-\tfrac1{16}(6-N_s)\,\mathsf Z,\\
  24\pi\textstyle\int\mathsf D[\sigma_{\mathrm{fs}}]&=\tfrac45N_{\mathrm{tot}}\,\mathsf A-\bigl(\tfrac3{10}N_{\mathrm{tot}}+2n_D\bigr)\mathsf Y+\tfrac18(6-N_s)\,\mathsf Z,
  \end{aligned}
\]
where for \(n_D>0\) the Dirac weights of the paragraph on content dependence are used.

\emph{Intrinsic curvature and the weight \(\kappa_X\).} The term in \(R_\Sigma\) has unit weight and \(\mathsf D[R_\Sigma]\) is a total derivative, so the Euler density of \(\Sigma\) has no first-order datum and does not combine with the datum \(-\kappa_X\mathsf Z\) of the preceding paragraph. That datum is the first variation of \(\int_\Sigma\sqrt{G_\Sigma}\,X\,\mathrm d^2x\), which on the background equals \(\tfrac12\int_\Sigma|\partial\ln\sqrt{G_\Sigma}|^2\,\mathrm d^2x\) with the flat sum, a Liouville-type functional in the coordinates of the chart. In every replica \(\mathsf Z\) combines only with the tangential term of \(N_{\mathrm{tot}}E_s\), and its coefficient is proportional to \(6-N_s\) for every \(n_D\). For \(N_s=6\) the datum of \(\kappa_X\) therefore cancels in the complete first-order logarithmic functional, which along these directions then consists of \(\mathsf A\) and \(\mathsf Y\), data of the metric \(G\).

\emph{The d-term.} The edge density \(-R_\Sigma/24\pi\) of the Gauss-law edge sector, and the weighted edge density of the paragraph on contact terms with a weight that is a function of \(\rho\), have zero integrated first-order data, since the induced metric stays conformally flat and \(\rho\) is unchanged. Terms quadratic in the extrinsic curvature have no first-order datum, and the Kabat-type contact \(-(R_\Sigma-R_{ii})/24\pi\) gives \(-16\mathsf A/24\pi\) and no \(\mathsf Y\). The datum \(\mathsf Y\) is therefore carried only by \(R_G\), by \(R_{ijij}\) through \(W\), and by \(\tau_\Omega\). Its coefficient vanishes only for \(N_{\mathrm{tot}}=0\) in the periodic replica, only for \(N_{\mathrm{tot}}=40\kappa_X\) in the completed replica, and for no content with \(N_s,n_D\ge0\) in the fixed-state replica.

\emph{The content \((N_s,n_D)=(6,2)\).} Here \(N_{\mathrm{tot}}=\kappa_X=0\), so the periodic and completed functionals vanish identically, and the fixed-state functional is \(-4\mathsf Y/24\pi\). Pointwise its first-order density is
\[
  \frac{2}{24\pi\,F(0)^2}\bigl(d_4\,\partial_3b-d_3\,\partial_4b-b\,\Delta_\perp\delta\omega_{34}\bigr),
\]
with no term in \(\delta a\): the area variation and the datum of \(\kappa_X\) cancel, and the d-term is the whole first-order logarithmic response of the fixed-state replica along these directions. It is nonzero on the fixed-area direction of the preceding paragraph. The difference of the two replicas, \(24\pi(\sigma_{\mathrm{cmp}}-\sigma_{\mathrm{fs}})\), equals \(\tau_\Omega-\tfrac32\bar a_1^{\mathrm{bos}}\) and removes it: \(\tau_\Omega\) gives \(16\mathsf A+2\mathsf Y\) and \(-\tfrac32\bar a_1^{\mathrm{bos}}\) gives \(-16\mathsf A+2\mathsf Y\), so each carries half of the d-term and their area parts cancel.

The pointwise formulas were checked in exact rational arithmetic at eight radial backgrounds, on directions whose jets span the space of closed first-order directions with \(\delta\rho=0\) at the point (of dimension \(56\)), so that at each of these backgrounds they hold for every such direction; the formulas for \(R_G\) and \(R_{ijij}\) fail without \(\delta\rho=0\), the one for \(R_G\) fails without closedness, and both fail on a non-radial background. These statements are for the Poisson limit, the Gaussian order, one loop, \(\alpha=1\), radial block backgrounds, first order in \(t\), the three recorded replicas with one common proper-time limit and cross terms at first order in \(1-n\), and the two hypotheses above. They do not treat the induced-action side of these data, second order in \(t\), non-radial backgrounds, Moyal corrections, the Lorentzian section or the emergent metric. The wedge is a region of the chart of the Poisson limit, which uses Assumption~\ref{ass:dictionary}, and its identification with a region of the emergent spacetime uses Assumption~\ref{ass:emergent-op}. They do not establish fixed-volume stationarity of the tensor block or derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

## Verification scripts

All scripts are in `proposals/215-b-mixed-logorder-sigma-functional/`. `jet211.py` is copied byte-identically from item 211 (sha1 bebefc5555828cdb0cb599824ff9230f2c761c1f).

| Script | sha1 (12) | What it checks |
|---|---|---|
| jet215.py | 269f1cbd2a0c | Riemann, normal projections R_ii/R_ijij/W, intrinsic R_Sigma, connection-sector bundle curvature and tau_Omega (frame or fixed J), jet data |
| verify215_span.py | 6c717c435a4f | per background: dim V = 56 exactly; draws fixed-volume closed directions until their jets span V (DomainMatrix rank); checks (R) (Rn) (Ri) (RS) (T) (E) (X) (GC) (W) on each; background values |
| verify215.py | 054b1e229942 | teeth (delta rho, closedness, non-radial, perturbed coefficient), J-independence, recorded tau relation, conformal h, k = O(t), psi/chi realisation, fixed-area witness of the (6,2) fs density, Liouville identity |
| coeff215.py | 378ffe1c2367 | integration map, three replica functionals, (6 - N_s) factor, (6,2) values, independent recorded (6,2) formula, contact split, Kabat/edge, Y-zero loci, teeth |
| make215_r1.py | 066f3cd72e0f | PRE pin, anchor, kit guards with 23 positive controls, escape survival (rho->CR, bar->0x08 controls), 42 command counts, 24 content pins, overclaim and Kabat-sign controls, splice, POST |
| test_pins_r1.py | eefbf1413893 | PRE/SRC/INS/POST pins, insert-only, closer 12 -> 13, mutation controls |
| cert215_r1.py | b88f6761a186 | out-of-repo two-pass compile of POST, overfull/undefined scan, probes |
| edit215_r1.py | 1b7699db3752 | drafting byte edits (exactly-once; TeX backslash via bytes([92])) |
| probe215.py | 2c69db6a99a7 | exploratory fit (not part of the proof) |

### Reproduction pack

Run from the repository root (python 3; sympy).

```
python proposals/215-b-mixed-logorder-sigma-functional/coeff215.py
  -> "Z coefficient proportional to (6 - N_s) ...: True", "(N_s, n_D) = (6, 2): {'per': [0, 0, 0], 'cmp': [0, 0, 0], 'fs': [0, -4, 0]}",
     "recorded (6,2) density ... integrates to -4*Y", "COEFF215 PASS"            (< 5 s)
python proposals/215-b-mixed-logorder-sigma-functional/verify215.py
  -> "checks PASS=27 FAIL=0 | CONTROLS fired=17 dead=0", "VERIFY215 PASS"        (~20 s)
VERIFY_SEED=90731 python proposals/215-b-mixed-logorder-sigma-functional/verify215.py   (off-default)
  -> "VERIFY215 PASS (PASS=27 FAIL=0)"
BGSET=default BGIDX=k python proposals/215-b-mixed-logorder-sigma-functional/verify215_span.py   (k = 0..3)
BGSET=alt     BGIDX=k python proposals/215-b-mixed-logorder-sigma-functional/verify215_span.py   (k = 0..3)
  -> each: "dim V ... = 56", "spanning samples 56 rank 56 = dim V 56", "checks PASS=617 FAIL=0 []", "VERIFY215-SPAN <set> <k> PASS"
     (90-140 s each; run one at a time under the 5-min cap)
python proposals/215-b-mixed-logorder-sigma-functional/make215_r1.py
  -> SELFTEST PASS (23 ...); PRE 36c529d7...; anchor PRE line 2856; all CTRL-FIRED; POST 7052f87f...
python proposals/215-b-mixed-logorder-sigma-functional/test_pins_r1.py   -> "ALL PINS VERIFIED"
python proposals/215-b-mixed-logorder-sigma-functional/cert215_r1.py     -> "CERT215-R1 PASS"
```

Saved outputs:
- coeff215-output.txt
- verify215-output.txt
- verify215-seed90731-output.txt
- span_default_{0..3}-output.txt
- span_alt_{0..3}-output.txt
- make215_r1-output.txt
- test_pins_r1-output.txt
- cert215_r1-output.txt
- edit215_r1-output.txt

**Kit lines (make215_r1-output.txt):**

```
SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)
PRE    sha1 36c529d76d2961804a2dba2e95457b0da177fa66  1299457 B
PAYLOAD source 9108 B (sha1 ea7143e4580a4de4dee923b2afa56d6b568dddb3) -> CRLF INS 9155 B (sha1 8e5136231d431292514893deaabf88977cfee889), CRLF=46
GUARD  escape survival identical; CTRL fires on \rho -> CR+ho and \bar -> BS-char+ar (the item-211 incidents)
GUARD  kit payload guards: all pass (598 labels checked)
CTRL   label guard fires on an undefined reference
payload guards: CLEAN
CTRL-FIRED bom
CTRL-FIRED bare-lf
CTRL-FIRED bare-cr
CTRL-FIRED control-byte
CTRL-FIRED double-blank
CTRL-FIRED trailing-ws
CTRL-FIRED label:no-such-label-kit
CTRL-FIRED display-balance
CTRL-FIRED inline-balance
CTRL-FIRED brace-balance
CTRL-FIRED long-inline
CTRL-FIRED non-ascii
CTRL-FIRED start
CTRL-FIRED closer
CTRL-FIRED closer-count
CTRL-FIRED closure-claim
CTRL-FIRED process-language
CTRL-FIRED new-label
CTRL-FIRED escape-tail
CTRL-FIRED inline-split
CTRL-FIRED double-backslash-cmd
CTRL-FIRED orphan-name
CTRL-FIRED token-count:\rho
CTRL   anchor-uniqueness control fires
CTRL   blank-line-join control fires
POST   sha1 7052f87fc71fa36fcb250e0363b0c4847fd87729  1308612 B  (PRE + 9155 B); insert-only by slicing; B closer 12 -> 13
CTRL   idempotence control fires on a second splice
PRE   sha1 36c529d76d2961804a2dba2e95457b0da177fa66  1299457 B
POST  sha1 7052f87fc71fa36fcb250e0363b0c4847fd87729  1308612 B
anchor PRE line 2856, POST line 2902
payload POST lines 2856-2901
```

**Pins:**
- PRE: 36c529d76d2961804a2dba2e95457b0da177fa66, 1,299,457 B.
- SRC: ea7143e4580a4de4dee923b2afa56d6b568dddb3, 9108 B (LF).
- INS: 8e5136231d431292514893deaabf88977cfee889, 9155 B, 46 CRLF (CRLF, ending in a blank CRLF).
- POST: 7052f87fc71fa36fcb250e0363b0c4847fd87729, 1308612 B.
- Placement: payload at POST L2856-2901, anchor at POST L2902.
- B closer count: 12 -> 13.

**CERT (cert215_r1-output.txt):**

```
overfull boxes (pt, source lines): []
overfull boxes in the payload lines 2856-2901 of POST appH: []
7052f87fc71fa36fcb250e0363b0c4847fd87729 chapters/appH-microscopic-proofs.tex (1308612 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 563 pages, 4032184 bytes
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
CERT PASS
negative probes: {'Problem B is closed': 0, 'stationarity is derived': 0, 'supplies the required term': 0, 'selects the replica': 0} | controls fired: True | pdf text bytes: 1399629
closer count (PDF): 13 | source count: 13
kit ok -> True | scratch removed: True
CERT215-R1 PASS
```

**Invariants to reproduce by hand:**
- Int D[R_G] = -16A + 2Y.
- Int D[R_ijij] = -16A - 2Y.
- Int D[R_ii] = -16A.
- Z coefficients: (6 - N_s)/8, -(6 - N_s)/16 and (6 - N_s)/8.
- (6,2) fixed-state: -4Y. Its pointwise density 2(Jt - b lpw)/F^2 equals -136/75 and -688/27 on the fixed-area witness at the two V6 backgrounds.

## Decisions Taken

- **Route.** I computed the complete functional in the recorded replica densities instead of building a new replica. This was the dispatched avenue 1, it reuses accepted ingredients, and it yields exact coefficients. I rejected computing new squashed-cone heat coefficients; they are needed only at second order, because k-bar = 0.
- **Definition of J for tau_Omega.** I used the frame-transported unit rotation, because it is covariant. I showed that the fixed matrix-index rotation gives the same first-order datum, so the choice is immaterial here.
- **R_Sigma - 3W written as R_ii - 2R_ijij.** I used the form that holds without total geodesy and checked that the Gauss identity holds at first order (GC).
- **Hypotheses H1 and H2 stated explicitly** rather than left implicit. H1 is the reflection-breaking caveat recorded by items 211/DtN. H2 is the locality/form argument for extrinsic terms.
- **Headline emphasis.** I put the positive identities first: the N_s = 6 cancellation of the kappa_X datum, and the d-term as the sole (6,2) fixed-state response together with its exact removal by the completion contacts. The bounded negative (Y coefficients) is recorded with its hypothesis class.

## Milestone assessment

Routine. The result consists of exact conditional identities in a stated class. It derives no critical-path step and closes no missing link.

## Status-label recommendation

- Critical-path list (ch17 L690-735 and the appH ledger): A, B, C, D1, E, F, G-derived, N.
- Affected label: Problem B only. It stays unchanged (OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL), and no change is recommended.

## Author decision needed

None.

## Remaining open step

To close the original target, the following would still be needed:
- the fixed-volume stationarity of S_D derived from the microscopic dynamics, including the area term and its relation to the emergent metric;
- removal of Assumption dictionary (via A) and of Assumption emergent-op.

Ranked follow-ups, derivation-first:

1. **Replica selection at (6,2) along mixed directions.** In this class the completed replica's first-order log functional vanishes, while the fixed-state one equals exactly -Y/6pi. A matrix-side derivation of the Dirac gluing and contact content would therefore decide log-order stationarity on these tensor directions. It is gated on the fermion replica gluing (appH, paragraph on fermion replica gluing) and on A for Assumption dictionary. What transfers from this package: the exact target value (-4Y vs 0) and the split of the contacts (+-16A + 2Y).
2. **Connection-sector reduced density matrix along P-breaking directions on nonconstant b.** This would remove H1, and it is avenue 2 of review 211-r2. A P-preserving direction with D[X] != 0 (avenue 3) would bypass it for the Z channel.
3. **The induced-action (Wald-type) side of A, Y and Z** in the variables (G, rho, dTheta) and (G, torsion). This is a comparison at log order; Dong's anomaly is O(k^2), so at first order it reduces to the Wald term.
4. **Second order in t, and non-radial F.** At second order the squashed-cone k^2 coefficients enter. Non-radial F gives the (12)-channel.

## Special instructions for the gatekeeper

**Must not be asserted:**
- that S_D is stationary;
- that the matrix state selects a replica;
- that the area term or the emergent metric is derived;
- that the tau formula is proved for all backgrounds. It is exact on spanning sets at the eight stated backgrounds; the R_G, R_ijij, R_Sigma and R_ii formulas are derived.

**Please re-check:**
- Step 2's cancellation of the Delta_perp and Delta_par terms by hand.
- The sign of the Kabat contact (-16A).
- The fs Y coefficient -(3/10)N_tot - 2n_D = -(3/10)(N_s + 2) - (4/5)n_D < 0.
- The claim that per and cmp vanish identically at (6,2). They do, because N_tot = kappa_X = 0 makes every recorded density coefficient vanish, which was already recorded at density level; the new content is the fs value and its pointwise form.

**Hypotheses.** H1 and H2 are explicit in the payload. Please judge whether H2's form argument (no dimension-one normal vector from (G, E, Omega)) is adequately scoped. Theta-dependent but non-operator data, such as d ln rho, are not invariants of the Laplace-type operator. The relative heat trace depends only on the operator, up to fibre gauge.

**Suggested off-default runs:** VERIFY_SEED=90731 for verify215.py, and SEED=<n> for verify215_span.py (it changes the samples while the spanning rank is still asserted).
