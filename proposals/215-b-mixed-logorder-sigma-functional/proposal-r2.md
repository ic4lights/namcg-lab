# Proposal 215-b-mixed-logorder-sigma-functional, round 2

## Result

The mathematical content is the r1 result, with its one sampled ingredient now verified symbolically for general jets.

**Finding 1 resolved by verification, not by a qualifier.** D[tau_Omega] = -D[R_ijij] now holds as an exact identity at a point of Sigma on a general radial block background. The check is exact symbolic arithmetic (sym215_r2.py):
- all eight background jet parameters F0, F1, b0, b3, b4, b33, b34, b44 are kept as symbols (only F0, b0 > 0 assumed);
- the identity is checked on a basis of the 56-dimensional space of second-order jets, at the point, of closed first-order directions with delta rho = 0;
- the data are linear in those jets, which is stated and also checked on a random combination.

This is the same kind of verification item 211 used for E_s and X. The same run also re-verifies the formulas for R_G, R_ijij, R_ii and R_Sigma as general-jet identities, and shows that the frame-transported and fixed matrix-index J give the same datum. Consequently:
- the completed and fixed-state functionals hold on every radial block background in the class (they no longer rest on a sampled relation);
- so do the (6,2) value -4Y/24pi and the contact split (+16A + 2Y, -16A + 2Y).

The τ identity is verified by computer algebra over general jets. It is not derived analytically by hand; Claim classification records this as C5.

With A = F'(0)F(0)^-3 Int delta a, Y = F(0)^-2 Int b Delta_perp delta omega_34 and Z = Int R_Sigma delta a (unchanged from r1):
- 24 pi Int D[sigma_per] = (4/5) N_tot A - (3/10) N_tot Y + (6 - N_s)/8 Z
- 24 pi Int D[sigma_cmp] = (16 kappa_X - (6/5) N_tot) A + (2 kappa_X - N_tot/20) Y - (6 - N_s)/16 Z
- 24 pi Int D[sigma_fs] = (4/5) N_tot A - ((3/10) N_tot + 2 n_D) Y + (6 - N_s)/8 Z

The positive identities are unchanged:
- at N_s = 6 the kappa_X datum Z cancels, in every replica and for every n_D;
- at (6,2) the periodic and completed functionals vanish identically, and the fixed-state functional is exactly the d-term -4Y/24pi;
- the two completion contacts each carry +2Y, with area parts +-16A that cancel.

**Finding 2, corrected independence statement.** (indep215_r2.py)
- For constant b: Y = Z = 0. Closedness gives Delta_perp delta omega_34 = d_3 d_4 - d_4 d_3, so Y = b F^-2 Int curl d = 0 for compact d_gamma; and R_Sigma = 0.
- For nonconstant b the three data are independent. In the construction, chi = d_3 v with v of compact support; equivalently Int chi dx^3 = 0 on every line. Then d_3 = 0 and d_4 = 2v, so d_gamma has compact support and the class is respected. The construction gives Y = -2 F^-2 Int v d_3 b, which is nonzero for a suitable compact v. If d_3 b vanishes identically, swap x^3 and x^4.

**Not established (unchanged):**
- stationarity of S_D;
- replica selection by the matrix state;
- the induced-action side of these data;
- H1, the connection-sector reduced density matrix along P-breaking directions;
- second order in t, non-radial backgrounds, Moyal corrections, the Lorentzian section and the emergent metric.

Everything stays conditional on Assumption dictionary and Assumption emergent-op. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Changes from r1

Review: review-r1.md (ACCEPT WITH REQUIRED REVISIONS, OPEN 0/2). Every finding is addressed below. The payload changes are exactly the four edits listed, made by edit215_r2.py: exactly-once byte replacements on payload_src_r1.tex, with backslashes built from bytes([92]). No other payload text changed (see payload_r1_r2.diff).

| Finding | Severity | Edit | Verification |
|---|---|---|---|
| 1: the τ relation was sampled but stated generally; the closing check sentence mixed derived and sampled formulas | major | (a) τ sentence: "exact arithmetic at the backgrounds stated below gives D[τ_Ω] = -D[R_ijij]" becomes "one has D[τ_Ω] = -D[R_ijij] at every point of Σ and on every radial block background". (b) Closing check sentence rewritten: "The pointwise formulas, including the one for τ_Ω, were checked in exact symbolic arithmetic at a point of Σ, with general jets of F and b, on a basis of the space of second-order jets at the point of closed first-order directions with δρ = 0, which has dimension 56; the data are linear in these jets, so the formulas hold for every such direction on every radial block background". The integrated display (∫D[τ_Ω] = 16A + 2Y) needs no qualifier because it is now general | **sym215_r2.py: the identity was proved symbolically on general jets (the preferred route), so the review's qualifier route was not needed.** SYM215-R2 PASS 24/0, 7 controls fired, 0 dead; off-default SYM_SEED=777 with 6 workers also PASS |
| 2: the independence sentence is false for constant b, and the construction leaves the compact-support class | major | Replaced by: "Since Δ_⊥δω_34 = ∂_3 d_4 - ∂_4 d_3 on Σ, constant b gives Y = 0, and also Z = 0 since then R_Σ = 0. For nonconstant b the three are independent: δω_34 = ψ + ½r²χ, with ψ, χ of compact support on Σ and ∫χ dx³ = 0 for every x⁴, so that χ = ∂_3 v with v of compact support, ... has δa = -2bψ, Δ_⊥δω_34 = 2χ, d_3 = 0 and d_4 = 2v, hence compact d_γ, and [display] Y = -2F(0)^-2 ∫_Σ v ∂_3 b d²x, which is nonzero for a suitable v, with x³ and x⁴ exchanged if ∂_3 b vanishes identically; so ..." The A/Z clause is kept | indep215_r2.py: INDEP215-R2 PASS 17/0, 5 controls fired. The construction was checked under the added condition, both pointwise (exact jets) and globally (exact integrals with C² compact bumps); Y = -8192/30625 ≠ 0 on a nonconstant b |
| 3: Y carriers omitted E_s | minor | "carried only by R_G, by R_ijij through W, and by τ_Ω" becomes "carried only by R_G (also through E_s, whose datum is ¼D[R_G] + ¼ ∂_γ ln b ∂_γ(δa/b²)), by R_ijij and by τ_Ω". The tangential term is the one in the item-211 formula for D[E_s] | sym-level: D[E_s] - ¼D[R_G] = tang/4 follows from the item-211 E_s formula (verify211_sym) and the R_G formula (sym215_r2 (R)). coeff215 is unchanged and gives Int D[E_s] = -4A + Y/2 + Z/8 |
| 4: "56" was attached to the infinite-dimensional direction space | minor | Merged into edit 1(b): "...on a basis of the space of second-order jets at the point of closed first-order directions with δρ = 0, which has dimension 56" | sym215_r2.py: the gauge-fixed parametrisation has 71 jet parameters, 15 of them solved by δρ = 0, leaving 56 free (printed on line 1 of the output); verify215_span.py also gives dim V = 56 |

The make215_r2.py guards confirm the edits were applied cleanly:
- replaced-wording guards: the six r1 phrases are absent from r2, and each injection control fires;
- per-command backslash deltas r1 -> r2 match the four edits exactly: 21 commands changed, 622 -> 712 backslashes, and the control fires on a dropped backslash;
- 32 content pins (8 new);
- no control bytes.

Diff of the payload source, r1 -> r2 (payload_r1_r2.diff; LF source):

```diff
16c16
< \(\mathsf D[R_\Sigma]=-\Delta_\parallel(\delta a/b^2)\), and \(\mathsf D[R_{ii}]\) follows from the Gauss equation, whose extrinsic terms are quadratic. For the normal-plane curvature of the connection sector, \(\tau_\Omega=\operatorname{tr}_V(\mathcal J\Omega^v_{12})\) with \(\mathcal J\) the rotation of the normal plane carried to the fibre by \(a^\mu\mapsto a^\mu\omega_{\mu\nu}\), exact arithmetic at the backgrounds stated below gives \(\mathsf D[\tau_\Omega]=-\mathsf D[R_{ijij}]\); the fixed rotation of the matrix index gives the same datum, and the value agrees with the sampled relation for \(\tau_\Omega\) recorded in the paragraph on the entropy assigned to the bundle curvature. With the data of the preceding paragraph,
---
> \(\mathsf D[R_\Sigma]=-\Delta_\parallel(\delta a/b^2)\), and \(\mathsf D[R_{ii}]\) follows from the Gauss equation, whose extrinsic terms are quadratic. For the normal-plane curvature of the connection sector, \(\tau_\Omega=\operatorname{tr}_V(\mathcal J\Omega^v_{12})\) with \(\mathcal J\) the rotation of the normal plane carried to the fibre by \(a^\mu\mapsto a^\mu\omega_{\mu\nu}\), one has \(\mathsf D[\tau_\Omega]=-\mathsf D[R_{ijij}]\) at every point of \(\Sigma\) and on every radial block background; the fixed rotation of the matrix index gives the same datum, and the value agrees with the sampled relation for \(\tau_\Omega\) recorded in the paragraph on the entropy assigned to the bundle curvature. With the data of the preceding paragraph,
23c23,27
< all integrals over \(\Sigma\). Since \(R_{ijij}=-8F'(0)F(0)^{-3}\) on \(\Sigma\), \(\mathsf A=-\tfrac18\int_\Sigma R_{ijij}\,\delta a\,\mathrm d^2x\), and \(\mathsf Y\) is half the integral of \(R_{ijij}\,\delta a-\sqrt{G_\Sigma}\,\delta R_{ijij}\), the part of the change of the normal-plane curvature not carried by the area variation. The three are independent: \(\delta\omega_{34}=\psi+\tfrac12r^2\chi\), with \(\psi\), \(\chi\) of compact support on \(\Sigma\), obtained from \(\varpi_4\) and a term of \(\varpi_2\) that vanishes at \(x^1=0\) and restores \(\delta\rho=0\), has \(\delta a=-2b\psi\) and \(\Delta_\perp\delta\omega_{34}=2\chi\); so \(\mathsf Y\) is independent of the other two, and \(\mathsf A\), \(\mathsf Z\) are independent when \(F'(0)\neq0\) and \(R_\Sigma\) is not constant.
---
> all integrals over \(\Sigma\). Since \(R_{ijij}=-8F'(0)F(0)^{-3}\) on \(\Sigma\), \(\mathsf A=-\tfrac18\int_\Sigma R_{ijij}\,\delta a\,\mathrm d^2x\), and \(\mathsf Y\) is half the integral of \(R_{ijij}\,\delta a-\sqrt{G_\Sigma}\,\delta R_{ijij}\), the part of the change of the normal-plane curvature not carried by the area variation. Since \(\Delta_\perp\delta\omega_{34}=\partial_3d_4-\partial_4d_3\) on \(\Sigma\), constant \(b\) gives \(\mathsf Y=0\), and also \(\mathsf Z=0\) since then \(R_\Sigma=0\). For nonconstant \(b\) the three are independent: \(\delta\omega_{34}=\psi+\tfrac12r^2\chi\), with \(\psi\), \(\chi\) of compact support on \(\Sigma\) and \(\int\chi\,\mathrm dx^3=0\) for every \(x^4\), so that \(\chi=\partial_3v\) with \(v\) of compact support, obtained from \(\varpi_4\) and a term of \(\varpi_2\) that vanishes at \(x^1=0\) and restores \(\delta\rho=0\), has \(\delta a=-2b\psi\), \(\Delta_\perp\delta\omega_{34}=2\chi\), \(d_3=0\) and \(d_4=2v\), hence compact \(d_\gamma\), and
> \[
>   \mathsf Y=-\frac{2}{F(0)^2}\int_\Sigma v\,\partial_3b\,\mathrm d^2x ,
> \]
> which is nonzero for a suitable \(v\), with \(x^3\) and \(x^4\) exchanged if \(\partial_3b\) vanishes identically; so \(\mathsf Y\) is independent of the other two, and \(\mathsf A\), \(\mathsf Z\) are independent when \(F'(0)\neq0\) and \(R_\Sigma\) is not constant.
37c41
< \emph{The d-term.} The edge density \(-R_\Sigma/24\pi\) of the Gauss-law edge sector, and the weighted edge density of the paragraph on contact terms with a weight that is a function of \(\rho\), have zero integrated first-order data, since the induced metric stays conformally flat and \(\rho\) is unchanged. Terms quadratic in the extrinsic curvature have no first-order datum, and the Kabat-type contact \(-(R_\Sigma-R_{ii})/24\pi\) gives \(-16\mathsf A/24\pi\) and no \(\mathsf Y\). The datum \(\mathsf Y\) is therefore carried only by \(R_G\), by \(R_{ijij}\) through \(W\), and by \(\tau_\Omega\). Its coefficient vanishes only for \(N_{\mathrm{tot}}=0\) in the periodic replica, only for \(N_{\mathrm{tot}}=40\kappa_X\) in the completed replica, and for no content with \(N_s,n_D\ge0\) in the fixed-state replica.
---
> \emph{The d-term.} The edge density \(-R_\Sigma/24\pi\) of the Gauss-law edge sector, and the weighted edge density of the paragraph on contact terms with a weight that is a function of \(\rho\), have zero integrated first-order data, since the induced metric stays conformally flat and \(\rho\) is unchanged. Terms quadratic in the extrinsic curvature have no first-order datum, and the Kabat-type contact \(-(R_\Sigma-R_{ii})/24\pi\) gives \(-16\mathsf A/24\pi\) and no \(\mathsf Y\). The datum \(\mathsf Y\) is therefore carried only by \(R_G\) (also through \(E_s\), whose datum is \(\tfrac14\mathsf D[R_G]+\tfrac14\partial_\gamma\ln b\,\partial_\gamma(\delta a/b^2)\)), by \(R_{ijij}\) and by \(\tau_\Omega\). Its coefficient vanishes only for \(N_{\mathrm{tot}}=0\) in the periodic replica, only for \(N_{\mathrm{tot}}=40\kappa_X\) in the completed replica, and for no content with \(N_s,n_D\ge0\) in the fixed-state replica.
45c49
< The pointwise formulas were checked in exact rational arithmetic at eight radial backgrounds, on directions whose jets span the space of closed first-order directions with \(\delta\rho=0\) at the point (of dimension \(56\)), so that at each of these backgrounds they hold for every such direction; the formulas for \(R_G\) and \(R_{ijij}\) fail without \(\delta\rho=0\), the one for \(R_G\) fails without closedness, and both fail on a non-radial background. These statements are for the Poisson limit, the Gaussian order, one loop, \(\alpha=1\), radial block backgrounds, first order in \(t\), the three recorded replicas with one common proper-time limit and cross terms at first order in \(1-n\), and the two hypotheses above. They do not treat the induced-action side of these data, second order in \(t\), non-radial backgrounds, Moyal corrections, the Lorentzian section or the emergent metric. The wedge is a region of the chart of the Poisson limit, which uses Assumption~\ref{ass:dictionary}, and its identification with a region of the emergent spacetime uses Assumption~\ref{ass:emergent-op}. They do not establish fixed-volume stationarity of the tensor block or derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
---
> The pointwise formulas, including the one for \(\tau_\Omega\), were checked in exact symbolic arithmetic at a point of \(\Sigma\), with general jets of \(F\) and \(b\), on a basis of the space of second-order jets at the point of closed first-order directions with \(\delta\rho=0\), which has dimension \(56\); the data are linear in these jets, so the formulas hold for every such direction on every radial block background; the formulas for \(R_G\) and \(R_{ijij}\) fail without \(\delta\rho=0\), the one for \(R_G\) fails without closedness, and both fail on a non-radial background. These statements are for the Poisson limit, the Gaussian order, one loop, \(\alpha=1\), radial block backgrounds, first order in \(t\), the three recorded replicas with one common proper-time limit and cross terms at first order in \(1-n\), and the two hypotheses above. They do not treat the induced-action side of these data, second order in \(t\), non-radial backgrounds, Moyal corrections, the Lorentzian section or the emergent metric. The wedge is a region of the chart of the Poisson limit, which uses Assumption~\ref{ass:dictionary}, and its identification with a region of the emergent spacetime uses Assumption~\ref{ass:emergent-op}. They do not establish fixed-volume stationarity of the tensor block or derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

## Target and status

Unchanged from r1, re-checked against the live sources (appH sha1 36c529d76d2961804a2dba2e95457b0da177fa66 = PRE):
- **Problem:** B (replica Ward identity / entanglement equilibrium).
- **Ledger label, verbatim:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17:** CRITICAL PATH; OPEN. The completion list is A, B, C, D1, E, F, G-derived, N, matching the dispatch; there is no discrepancy.
- **Original target (Missing step):** derive delta S_D = 0 for fixed-volume variations, including the tensor block, from the microscopic dynamics, together with the area term and its relation to the emergent metric.
- **Dependencies:**
  - Assumption dictionary and Assumption emergent-op;
  - the recorded replica densities of the content-dependence paragraph, including Equation (70) of Solodukhin2011 and the Dirac weights for n_D > 0.
- **Classification:** PROGRAMME-CONDITIONAL. Nothing is DERIVED for Problem B.

## Source reading

Digest + targeted reads. The live appH was re-hashed: 36c529d76d2961804a2dba2e95457b0da177fa66, 1,299,457 B. It equals PRE, so no integration has moved the anchor.

Read for r2:
- review-r1.md in full;
- the item-211 paragraph in appH (POST/PRE L2816-2855), for the definition d_γ = Σ_i ∂_i δω_{iγ} on Σ, the closedness identity ∂_3 d_4 - ∂_4 d_3 = Δ_⊥δω_34, and the D[E_s] display with the tangential term;
- proposal 211's verify211_sym.py, as the template for the general-jet check.

Everything else is as recorded in proposal-r1.md "Source reading". No definition, assumption, scope or status passage is edited (the payload is insert-only), so no full scan is required.

## Research and reasoning

Steps 1-4, 6 and 8 of proposal-r1.md are unchanged and are not repeated: the first-order metric; D[R_G], D[R_ijij], D[R_Sigma] and D[R_ii] by hand; integration and the replica functionals (coeff215); edge, extrinsic and Kabat terms. The gatekeeper re-derived them in review-r1. Steps 5 and 7 are replaced below.

### Step 5 (r2): D[tau_Omega] = -D[R_ijij] as a general-jet identity

**Locality.** Every quantity in the formulas is a scalar at a point of Sigma. It uses at most two nested x-derivatives of omega, Theta or G there:
- the bundle curvature Omega = dB + [B, B] has B ~ G Theta dTheta;
- the Riemann tensor uses second derivatives of G.

Its value at the origin is therefore a rational function of the x-degree <= 2 jets of the background and of d varpi there (jet215.py; same argument as jet211.py). The only square roots are sqrt(det G_Sigma) = b0^2 and the unit-normal normalisation sqrt(det G^{ij}) = F0^-2, which use only F0, b0 > 0.

**Background generality.**
- F = F(r^2) contributes F0 = F(0) and F1 = F'(0); terms in r^4 have x-degree 4 and do not enter.
- b(x^3, x^4) contributes b0 and five derivatives up to second order.
- The six parameters other than F0 and b0 are real symbols of either sign.
- A translation in (x^3, x^4) preserves the radial block form and moves the origin to any point of Sigma.

So an identity at the origin with these eight symbols holds at every point of Sigma on every radial block background.

**Direction generality (gauge-fixed parametrisation).** The space of closed 2-form jets of x-degree <= 2 is d(cubic one-forms) and has dimension 140 - 69 = 71: the kernel is d of quartic functions modulo constants. Fix the gauge:
- varpi_1 = 0;
- varpi_2 contains only monomials with x^1;
- varpi_3 contains only monomials with x^1 or x^2;
- varpi_4 contains only monomials with x^1, x^2 or x^3;
- in each component, degree 1 to 3.

That gives 15 + 25 + 31 = 71 coefficients. The map to d varpi is injective: a gauge function f that keeps the slice must have d_1 f = 0, then d_2 f = 0, then d_3 f = 0, then d_4 f = 0, so df = 0. Since 71 equals the dimension of the target, it is also onto.

delta rho = 0 through x-degree 2 is 15 linear equations, solved uniquely for the 15 coefficients of varpi_2. The solution is rational in the background symbols. That leaves 56 free coefficients, a basis of the space of second-order jets at the point of closed first-order directions with delta rho = 0; dim V = 56 was found independently in r1 by verify215_span.py.

**Linearity.**
- The t-truncation at degree 1 is exact for first-order data.
- The t^1 parts of Theta, G, G^-1, rho, sqrt(G_Sigma), the curvatures and tau are linear in d varpi.
- The delta-rho solution is linear in the free coefficients.

Hence each D[Q] is a linear form in the 56 coefficients, with coefficients in Q(F0, ..., b44). An identity between such forms holds for every direction if and only if it holds on the 56 basis vectors. sym215_r2.py checks this on the basis with the background symbolic. It also recomputes a random rational combination of 8 basis directions from scratch and confirms both linearity and the identities on it.

**Checks** (all exact: sp.cancel of the difference is 0):
- (R), (Rn), (Ri), (RS) of r1;
- (T) D[tau] + D[R_ijij] = 0;
- (Tfix): the fixed matrix-index J gives the same D[tau];
- the background values tau = -R_ijij = 8 F1/F0^3 for both J.

**Teeth** (each fires):
- D[tau] is not identically zero on the basis;
- the sign flip D[tau] = +D[R_ijij] is rejected;
- adding Jt/F0^2 is rejected;
- D[tau] = -D[R_G] is rejected;
- dropping the lpw term of (Rn) is rejected;
- every formula term (delta a, lpw, Jt, Delta_par(delta a/b^2)) is exercised;
- delta a, lpw and Jt are linearly independent forms on the jet space.

The r1 teeth for the hypotheses (delta rho, closedness, non-radial) stay in verify215.py, which was re-run.

**Status of the τ identity.** It is an established identity in the class, verified by exact computer algebra on general jets. I give no analytic hand derivation. A partial reason for it is that the first-order change of the unit generator J pairs to zero with Omega-bar_12 proportional to J-bar, which explains the J-independence. The value itself is computed, not explained.

### Step 7 (r2): independence of A, Y, Z, corrected

**Constant b.** By closedness (item-211 paragraph), Delta_perp delta omega_34 = d_3 d_4 - d_4 d_3 on Sigma, so Y = b F^-2 Int (d_3 d_4 - d_4 d_3) = 0 for compact d_gamma. R_Sigma = -2 b^-2 Delta ln b = 0, so Z = 0. Only A survives.

**Nonconstant b.**
- Take psi, v of compact support on Sigma and chi = d_3 v. This is equivalent to chi compact with Int chi dx^3 = 0 for every x^4.
- Set varpi_4 = Int^{x^3} psi + (1/2) r^2 v, plus the fixed-volume completion in varpi_2, a multiple of x^1. Then delta omega_34 = psi + (1/2) r^2 chi.
- delta omega_{i4} = x^i v, so d_4 = 2v and d_3 = 0. The completion term has no x^2-linear part without x^1, so it does not enter d_gamma. Hence d_gamma has compact support.
- On Sigma, delta a = -2 b psi and Delta_perp delta omega_34 = 2 chi.
- Y = F^-2 Int b 2 d_3 v = -2 F^-2 Int v d_3 b. If d_3 b is not identically zero, take v a bump where d_3 b has fixed sign; then Y != 0. If d_3 b vanishes identically, b depends on x^4 only and d_4 b is not identically zero, so use the swapped construction (chi = d_4 v, varpi_3 = -Int^{x^4} psi - (1/2) r^2 v, d_3 = -2v), which gives Y = -2 F^-2 Int v d_4 b.
- The psi part gives A = -2 F'F^-3 Int b psi and Z = -2 Int R_Sigma b psi with Y = 0. The chi part gives Y with A = Z = 0. So Y is independent of A and Z.
- A and Z are independent when F'(0) != 0 and R_Sigma is not constant, by two psi's with independent (Int b psi, Int R_Sigma b psi).

**indep215_r2.py checks:**
- Pointwise (exact jets, both versions): delta rho = 0, (d_3, d_4) as constructed, lpw = 2 chi, delta a = -2 b psi, and closedness lpw = curl d.
- Globally (exact integrals over [-1, 1]^2 with v = (1 - x3^2)^3 (1 - x4^2)^3 (1 + x3/2)):
  - Int chi dx^3 = 0;
  - d_4 = 2v vanishes at x^3 = 1;
  - Y = -8192/30625 on b = 3 + x3 + x4^2/2;
  - Int Jt = -Int b lpw;
  - Y = 0 for constant b, both on the construction and on a generic compact d;
  - the swap for b = b(x^4).
- Rank 3 of (A, Y, Z) at 30-digit quadrature, |det| = 0.00315.
- Teeth:
  - without the line-integral condition, d_4 is not compact;
  - Int Jt = -Int b lpw then fails by the boundary term;
  - constant b would then give Y != 0;
  - the unswapped construction is blind when d_3 b = 0;
  - F1 = 0 drops the rank.

### Literature

No citation is added or changed. As in r1, Solodukhin2011 enters only through the recorded densities.

### Comparison with the original target

Unchanged from r1. The package records one exact piece: the complete first-order log-order Sigma functional along tensor (mixed, delta rho = 0) directions in the conditional class. It is now general on radial block backgrounds without a sampled ingredient. It does not establish stationarity, does not derive the replica, and does not relate the data to the emergent metric.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | delta G = 2 phi (G_perp - G_par) + mixed; h conformally flat on Sigma; k = O(t) | established derivation (class) |
| C2 | D[R_G] = -16F'F^-3 delta a - 2Jt/F^2 | established derivation; general-jet symbolic verification (r2) |
| C3 | D[R_ijij] = -16F'F^-3 delta a - 2 b lpw/F^2 | established derivation; general-jet symbolic verification (r2) |
| C4 | D[R_Sigma] = -Delta_par(delta a/b^2); D[R_ii] via Gauss | established derivation; general-jet symbolic verification (r2) |
| C5 | D[tau_Omega] = -D[R_ijij], independent of the unit J | established identity in the class by exact general-jet computer algebra on a basis of the 56-dim jet space (r2; was "sampled" in r1). No analytic hand derivation |
| C6 | Integrated data and the three replica functionals | conditional result (recorded densities, H1, H2, formal Dirac weights for n_D > 0); no longer rests on sampling |
| C7 | Z coefficient proportional to (6 - N_s) in all replicas and for every n_D; the kappa_X datum is a Liouville-type variation | conditional result (C6) |
| C8 | Edge, extrinsic and Kabat terms carry no Y; Y only via R_G (also through E_s), R_ijij, tau | conditional (H2; recorded densities) |
| C9 | (6,2): per = cmp = 0; fs = -4Y/24pi, pointwise 2(Jt - b lpw)/(24 pi F^2); contacts +-16A + 2Y | conditional result |
| C10 | Constant b: Y = Z = 0. Nonconstant b: A, Y, Z independent (compact construction; A/Z need F'(0) != 0 and nonconstant R_Sigma) | established derivation (r2 corrected) |
| H1 | Replica partition function = background integral on the cover along P-breaking directions | hypothesis (explicit) |
| H2 | Log coefficient = integral of the recorded density + O(k^2) | hypothesis (form argument) |
| - | Stationarity of S_D; induced-action side; replica selection; emergent metric | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`.

**Placement and splice:** the same as r1.
- One paragraph, insert-only, directly after the item-211 paragraph (which ends with "...do not derive Assumption~ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.").
- It goes before the unique two-line anchor at PRE L2856: "paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}" + CRLF + "The nearest published analogues compute entanglement". The backslash before "paragraph" and "ref" is omitted here; make215_r2.py builds it from bytes([92]).
- The anchor occurs exactly once, and is preceded by a blank CRLF line (asserted in make215_r2.py).
- All existing text is kept, and no sentence is replaced.

**Closer:** "Problem~B remains open and PROGRAMME CONDITIONAL." occurs once, at the end. The count goes 12 -> 13 (source and PDF).

**References:** ass:dictionary, ass:emergent-op, ass:EE, each used once and defined (checked against the kit's 598 labels).

**Not added:** no label, no citation, no status token. "PROGRAMME CONDITIONAL" appears only in the closer.

**Stale passages elsewhere:** none.

The block below is payload_src_r2.tex byte for byte (LF). INS is its CRLF form plus a trailing blank CRLF.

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
\(\mathsf D[R_\Sigma]=-\Delta_\parallel(\delta a/b^2)\), and \(\mathsf D[R_{ii}]\) follows from the Gauss equation, whose extrinsic terms are quadratic. For the normal-plane curvature of the connection sector, \(\tau_\Omega=\operatorname{tr}_V(\mathcal J\Omega^v_{12})\) with \(\mathcal J\) the rotation of the normal plane carried to the fibre by \(a^\mu\mapsto a^\mu\omega_{\mu\nu}\), one has \(\mathsf D[\tau_\Omega]=-\mathsf D[R_{ijij}]\) at every point of \(\Sigma\) and on every radial block background; the fixed rotation of the matrix index gives the same datum, and the value agrees with the sampled relation for \(\tau_\Omega\) recorded in the paragraph on the entropy assigned to the bundle curvature. With the data of the preceding paragraph,
\[
  \begin{aligned}
  &\textstyle\int\mathsf D[R_G]=-16\mathsf A+2\mathsf Y,\quad \int\mathsf D[R_{ii}]=-16\mathsf A,\quad \int\mathsf D[R_{ijij}]=-16\mathsf A-2\mathsf Y,\\
  &\textstyle\int\mathsf D[\tau_\Omega]=16\mathsf A+2\mathsf Y,\quad \int\mathsf D[R_\Sigma]=0,\quad \int\mathsf D[E_s]=-4\mathsf A+\tfrac12\mathsf Y+\tfrac18\mathsf Z,\quad \int\mathsf D[X]=\mathsf Z,
  \end{aligned}
\]
all integrals over \(\Sigma\). Since \(R_{ijij}=-8F'(0)F(0)^{-3}\) on \(\Sigma\), \(\mathsf A=-\tfrac18\int_\Sigma R_{ijij}\,\delta a\,\mathrm d^2x\), and \(\mathsf Y\) is half the integral of \(R_{ijij}\,\delta a-\sqrt{G_\Sigma}\,\delta R_{ijij}\), the part of the change of the normal-plane curvature not carried by the area variation. Since \(\Delta_\perp\delta\omega_{34}=\partial_3d_4-\partial_4d_3\) on \(\Sigma\), constant \(b\) gives \(\mathsf Y=0\), and also \(\mathsf Z=0\) since then \(R_\Sigma=0\). For nonconstant \(b\) the three are independent: \(\delta\omega_{34}=\psi+\tfrac12r^2\chi\), with \(\psi\), \(\chi\) of compact support on \(\Sigma\) and \(\int\chi\,\mathrm dx^3=0\) for every \(x^4\), so that \(\chi=\partial_3v\) with \(v\) of compact support, obtained from \(\varpi_4\) and a term of \(\varpi_2\) that vanishes at \(x^1=0\) and restores \(\delta\rho=0\), has \(\delta a=-2b\psi\), \(\Delta_\perp\delta\omega_{34}=2\chi\), \(d_3=0\) and \(d_4=2v\), hence compact \(d_\gamma\), and
\[
  \mathsf Y=-\frac{2}{F(0)^2}\int_\Sigma v\,\partial_3b\,\mathrm d^2x ,
\]
which is nonzero for a suitable \(v\), with \(x^3\) and \(x^4\) exchanged if \(\partial_3b\) vanishes identically; so \(\mathsf Y\) is independent of the other two, and \(\mathsf A\), \(\mathsf Z\) are independent when \(F'(0)\neq0\) and \(R_\Sigma\) is not constant.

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

\emph{The d-term.} The edge density \(-R_\Sigma/24\pi\) of the Gauss-law edge sector, and the weighted edge density of the paragraph on contact terms with a weight that is a function of \(\rho\), have zero integrated first-order data, since the induced metric stays conformally flat and \(\rho\) is unchanged. Terms quadratic in the extrinsic curvature have no first-order datum, and the Kabat-type contact \(-(R_\Sigma-R_{ii})/24\pi\) gives \(-16\mathsf A/24\pi\) and no \(\mathsf Y\). The datum \(\mathsf Y\) is therefore carried only by \(R_G\) (also through \(E_s\), whose datum is \(\tfrac14\mathsf D[R_G]+\tfrac14\partial_\gamma\ln b\,\partial_\gamma(\delta a/b^2)\)), by \(R_{ijij}\) and by \(\tau_\Omega\). Its coefficient vanishes only for \(N_{\mathrm{tot}}=0\) in the periodic replica, only for \(N_{\mathrm{tot}}=40\kappa_X\) in the completed replica, and for no content with \(N_s,n_D\ge0\) in the fixed-state replica.

\emph{The content \((N_s,n_D)=(6,2)\).} Here \(N_{\mathrm{tot}}=\kappa_X=0\), so the periodic and completed functionals vanish identically, and the fixed-state functional is \(-4\mathsf Y/24\pi\). Pointwise its first-order density is
\[
  \frac{2}{24\pi\,F(0)^2}\bigl(d_4\,\partial_3b-d_3\,\partial_4b-b\,\Delta_\perp\delta\omega_{34}\bigr),
\]
with no term in \(\delta a\): the area variation and the datum of \(\kappa_X\) cancel, and the d-term is the whole first-order logarithmic response of the fixed-state replica along these directions. It is nonzero on the fixed-area direction of the preceding paragraph. The difference of the two replicas, \(24\pi(\sigma_{\mathrm{cmp}}-\sigma_{\mathrm{fs}})\), equals \(\tau_\Omega-\tfrac32\bar a_1^{\mathrm{bos}}\) and removes it: \(\tau_\Omega\) gives \(16\mathsf A+2\mathsf Y\) and \(-\tfrac32\bar a_1^{\mathrm{bos}}\) gives \(-16\mathsf A+2\mathsf Y\), so each carries half of the d-term and their area parts cancel.

The pointwise formulas, including the one for \(\tau_\Omega\), were checked in exact symbolic arithmetic at a point of \(\Sigma\), with general jets of \(F\) and \(b\), on a basis of the space of second-order jets at the point of closed first-order directions with \(\delta\rho=0\), which has dimension \(56\); the data are linear in these jets, so the formulas hold for every such direction on every radial block background; the formulas for \(R_G\) and \(R_{ijij}\) fail without \(\delta\rho=0\), the one for \(R_G\) fails without closedness, and both fail on a non-radial background. These statements are for the Poisson limit, the Gaussian order, one loop, \(\alpha=1\), radial block backgrounds, first order in \(t\), the three recorded replicas with one common proper-time limit and cross terms at first order in \(1-n\), and the two hypotheses above. They do not treat the induced-action side of these data, second order in \(t\), non-radial backgrounds, Moyal corrections, the Lorentzian section or the emergent metric. The wedge is a region of the chart of the Poisson limit, which uses Assumption~\ref{ass:dictionary}, and its identification with a region of the emergent spacetime uses Assumption~\ref{ass:emergent-op}. They do not establish fixed-volume stationarity of the tensor block or derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

## Verification scripts

All scripts are in `proposals/215-b-mixed-logorder-sigma-functional/`. The r1 files are untouched.

| Script | sha1 (12) | What it checks |
|---|---|---|
| sym215_r2.py (new) | e488f8d96410 | general-jet symbolic verification of (R), (Rn), (Ri), (RS), (T) and (Tfix) on a basis of the 56-dim jet space, plus a linearity check and 7 teeth |
| indep215_r2.py (new) | 43731fb3bab4 | Finding 2 construction: pointwise jets, exact global integrals, constant-b and swap cases, rank, 5 teeth |
| edit215_r2.py (new) | dc57e29215ef | r1 -> r2 payload byte edits (exactly once; r1 source pinned; TeX backslash = bytes([92]); newline placeholder) |
| make215_r2.py (new) | 89e2c77cdf71 | PRE pin, anchor, kit guards with 23 controls, escape survival, 42 command counts, r1 -> r2 per-command deltas, 6 replaced-wording guards, 32 content pins, overclaim/label/Kabat controls, splice, POST |
| test_pins_r2.py (new) | f4fc4db05f68 | PRE/SRC/INS/POST pins, insert-only, placement, closer 12 -> 13, mutation controls |
| cert215_r2.py (new) | c6e7630f7949 | out-of-repo compile of POST; overfull/undefined scan; new probes absent from live appH and present once in the PDF; negative probes |
| build_proposal215_r2.py (new) | 0d2d9a8dcc7f | assembles this file; latex block == payload_src_r2.tex |
| jet215.py / jet211.py | 269f1cbd2a0c / bebefc555582 | unchanged r1 jet libraries |
| verify215.py, verify215_span.py, coeff215.py | 054b1e229942, 6c717c435a4f, 378ffe1c2367 | unchanged; re-run for r2 (verify215 default and seed 4471, coeff215) |

### Reproduction pack

Run from the repository root (python 3, sympy, mpmath). Every run stays under the 5-minute cap.

```
python proposals/215-b-mixed-logorder-sigma-functional/sym215_r2.py            (12 workers; ~30 s wall)
  -> line 1 "15 coefficients solved by delta rho = 0, 56 free"; "(T) holds identically on every basis direction";
     "(Tfix) ..."; "background: tau_Omega = -R_ijij at t^0 (both J), R_ijij = -8*F1/F0**3";
     "checks PASS=24 FAIL=0 | CONTROLS fired=7 dead=0"; "SYM215-R2 PASS"
SYM_SEED=777 python proposals/215-b-mixed-logorder-sigma-functional/sym215_r2.py 6     (off-default; ~65 s)
  -> "SYM215-R2 PASS (PASS=24 FAIL=0)"
python proposals/215-b-mixed-logorder-sigma-functional/indep215_r2.py          (~6 s)
  -> "Y = -2 F^-2 int d_3 b v = -8192/30625 != 0"; "checks PASS=17 FAIL=0 | CONTROLS fired=5 dead=0"; "INDEP215-R2 PASS"
python proposals/215-b-mixed-logorder-sigma-functional/verify215.py            -> "VERIFY215 PASS (PASS=27 FAIL=0)", 17 controls fired
VERIFY_SEED=4471 python proposals/215-b-mixed-logorder-sigma-functional/verify215.py   -> "VERIFY215 PASS (PASS=27 FAIL=0)"
python proposals/215-b-mixed-logorder-sigma-functional/coeff215.py             -> "COEFF215 PASS"
python proposals/215-b-mixed-logorder-sigma-functional/edit215_r2.py           -> four "applied", payload_src_r2.tex 9920 B sha1 a8abbbde...
python proposals/215-b-mixed-logorder-sigma-functional/make215_r2.py           -> kit lines below; POST 6568bdcf...
python proposals/215-b-mixed-logorder-sigma-functional/test_pins_r2.py         -> "ALL PINS VERIFIED"
python proposals/215-b-mixed-logorder-sigma-functional/cert215_r2.py           -> "CERT215-R2 PASS"
```

Saved outputs:
- sym215_r2-output.txt and sym215_r2-seed777-output.txt;
- indep215_r2-output.txt;
- verify215-r2-default-output.txt and verify215-r2-seed4471-output.txt;
- coeff215-r2-output.txt;
- edit215_r2-output.txt;
- make215_r2-output.txt;
- test_pins_r2-output.txt;
- cert215_r2-output.txt;
- splice-r2.txt and pins_r2.txt.

**sym215_r2-output.txt:**

```
gauge-fixed parametrisation: 15 coefficients solved by delta rho = 0, 56 free
linearity check: random rational combination of basis directions [7, 13, 18, 29, 37, 38, 40, 52]
computed 57 directions (56 basis + 1 combination); per-direction time: basis max 17.1s, sum 259.7s; combination 28.4s; wall 29.5s
S1 general background (8 symbols), all 56 basis directions
  ok: (R) holds identically on every basis direction
  ok: (Rn) holds identically on every basis direction
  ok: (Ri) holds identically on every basis direction
  ok: (RS) holds identically on every basis direction
  ok: (T) holds identically on every basis direction
  ok: (Tfix) holds identically on every basis direction
  ok: background: tau_Omega = -R_ijij at t^0 (both J), R_ijij = -8*F1/F0**3
  ok: background: R_ijij = -8 F1/F0^3 on Sigma
S2 linearity: random combination of 8 basis directions (independent computation)
  ok: combination datum DR = combination of basis data
  ok: combination datum DRijij = combination of basis data
  ok: combination datum DRii = combination of basis data
  ok: combination datum DRS = combination of basis data
  ok: combination datum Dtau = combination of basis data
  ok: combination datum Dtaufix = combination of basis data
  ok: combination datum da = combination of basis data
  ok: combination datum lpw = combination of basis data
  ok: combination datum Jt = combination of basis data
  ok: combination datum lapdab2 = combination of basis data
  ok: (R) holds on the combination
  ok: (Rn) holds on the combination
  ok: (Ri) holds on the combination
  ok: (RS) holds on the combination
  ok: (T) holds on the combination
  ok: (Tfix) holds on the combination
S3 teeth
  control FIRED: D[tau] is not identically zero on the basis (T is not vacuous)
  control FIRED: sign-flipped relation D[tau] = +D[R_ijij] is rejected
  control FIRED: relation perturbed by Jt/F0^2 (the R_G - R_ijij difference) is rejected
  control FIRED: D[tau] = -D[R_G] is rejected (tau tracks R_ijij, not R_G)
  control FIRED: dropping the lpw term of (Rn) is rejected
  control FIRED: every term of the formulas (delta a, Delta_perp dw34, Jt, Delta_par(da/b^2)) is exercised by the basis
  control FIRED: delta a, Delta_perp dw34 and Jt are linearly independent linear forms on the jet space
checks PASS=24 FAIL=0 | CONTROLS fired=7 dead=0
SYM215-R2 PASS (PASS=24 FAIL=0) elapsed 29.8s
```

**indep215_r2-output.txt:**

```
P pointwise realisation (exact jets at the origin; local polynomial representatives of psi, v)
  ok: x3 version: delta rho = 0
  ok: x3 version: (d_3, d_4) = (0, 1) as constructed
  ok: x3 version: Delta_perp dw34 = 2 chi = 2, delta a = -2 b psi = -3
  ok: x3 version: closedness Delta_perp dw34 = d_3 d_4 - d_4 d_3 at the point
  ok: x4 version: delta rho = 0
  ok: x4 version: (d_3, d_4) = (-1, 0) as constructed
  ok: x4 version: Delta_perp dw34 = 2 chi = 0, delta a = -2 b psi = -3
  ok: x4 version: closedness Delta_perp dw34 = d_3 d_4 - d_4 d_3 at the point
G global integrals over Sigma (supp in [-1,1]^2; exact)
  ok: int chi dx^3 = 0 for every x^4 (chi = d_3 v, v compact)
  ok: d_4 = 2 int_{-1}^{x^3} chi = 2 v vanishes at x^3 = 1: d_gamma has compact support
  ok: nonconstant b: Y = -2 F^-2 int d_3 b v = -8192/30625 != 0
  ok: int Jt = -int b Delta_perp dw34 holds for the compact construction
  ok: constant b: Y = 0 on the compact construction
  ok: constant b: Y = b F^-2 int curl d = 0 for a generic compact d_gamma
  ok: d_3 b = 0: the x3 construction gives Y = 0, the swapped one (chi = d_4 v) gives Y = -2 int d_4 b v != 0
G teeth
  control FIRED: without int chi dx^3 = 0 (chi = v) d_4 does not vanish for x^3 >= 1 (leaves the compact-support class)
  control FIRED: without it, int Jt = -int b Delta_perp dw34 fails on the square (boundary term b d_4 at x^3 = 1)
  control FIRED: without it, constant b would give Y = 2 b F^-2 int chi != 0
  control FIRED: the unswapped construction is blind when d_3 b = 0 (swap needed)
G independence of (A, Y, Z): 30-digit quadrature, F1 != 0, R_Sigma nonconstant
  ok: R_Sigma is not constant on the support
  ok: two psi directions and the chi direction give (A, Y, Z) of rank 3 (|det| = 0.00314752)
  control FIRED: with F1 = 0 (A column zero) the rank drops: the condition F1 != 0 is needed
checks PASS=17 FAIL=0 | CONTROLS fired=5 dead=0
INDEP215-R2 PASS (PASS=17 FAIL=0) elapsed 5.6s
```

**Kit and generator lines (make215_r2-output.txt):**

```
SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)
PRE    sha1 36c529d76d2961804a2dba2e95457b0da177fa66  1299457 B
GUARD  two-line anchor unique at PRE line 2856, directly after the item-211 paragraph
PAYLOAD source 9920 B (sha1 a8abbbded3a562dde953e31e403dba01d9ff57b5) -> CRLF INS 9971 B (sha1 6538a54e37b0a8eed777b693198d56c36ede561c), CRLF=50
GUARD  independent CRLF re-derivation matches the kit payload
GUARD  escape survival identical; CTRL fires on \rho -> CR+ho and \bar -> BS-char+ar (the item-211 incidents)
GUARD  backslash counts preserved for 42 commands; pinned counts rho=8, bar=3, tau=8, textstyle=5, Delta=8, mathsf=62, Sigma=33, kappa=9, frac=8, tfrac=18, begin=3, end=3; no control bytes
GUARD  per-command backslash deltas r1 -> r2 match the four edits exactly (21 commands changed; total 622 -> 712); CTRL fires on a dropped backslash
GUARD  replaced r1 wordings absent (6; each present once in r1); CTRL fires on re-injection
GUARD  content pins present exactly once (32): heading, hypotheses, reflection-hypothesis, extrinsic-hypothesis, R-formula, Rn-formula, RS-formula, tau-formula, J-independence, independence, constant-b, line-integral, compact-d, Y-v, swap, tau-general, Es-carrier, per, cmp-Z, Liouville, Z-6-Ns, edge-zero, Kabat, cmp-Y-zero, fs62, fs62-pointwise, contacts-split, symbolic, jet-dim, no-induced, no-stationarity, closer
GUARD  drafting sign error "16A/24pi" for the Kabat contact absent (CTRL fires on injection)
GUARD  overclaim tokens absent (14); CTRL fires on an injected "selects the replica"
GUARD  no label, no cite, no Status:, no CRITICAL PATH; PROGRAMME CONDITIONAL only inside the closer
GUARD  kit payload guards: all pass (598 labels checked)
CTRL   label guard fires on an undefined reference
GUARD  refs ass:dictionary, ass:emergent-op, ass:EE each once and defined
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
POST   sha1 6568bdcf5f51afcecc49497d348196b3a91af7e6  1309428 B  (PRE + 9971 B); insert-only by slicing; B closer 12 -> 13
CTRL   idempotence control fires on a second splice
PRE   sha1 36c529d76d2961804a2dba2e95457b0da177fa66  1299457 B
POST  sha1 6568bdcf5f51afcecc49497d348196b3a91af7e6  1309428 B
anchor PRE line 2856, POST line 2906
payload POST lines 2856-2905
```

**Pins:**
- PRE: 36c529d76d2961804a2dba2e95457b0da177fa66, 1299457 B (unchanged; re-hashed against live appH).
- SRC: a8abbbded3a562dde953e31e403dba01d9ff57b5, 9920 B (LF).
- INS: 6538a54e37b0a8eed777b693198d56c36ede561c, 9971 B, 50 CRLF (CRLF, ending in a blank CRLF).
- POST: 6568bdcf5f51afcecc49497d348196b3a91af7e6, 1309428 B.
- Placement: payload at POST L2856-2905, anchor at PRE L2856 / POST L2906.
- B closer count: 12 -> 13.

**CERT (cert215_r2-output.txt):**

```
new probes in live appH source (must be 0): {'Two hypotheses are added.': 0, 'which the preceding paragraph does not establish': 0, 'the fixed rotation of the matrix index gives the same datum': 0, 'a Liouville-type functional in the coordinates of the chart': 0, 'have zero integrated first-order data': 0, 'so each carries half of the d-term and their area parts cancel': 0, 'They do not treat the induced-action side of these data': 0, 'the three are independent': 0, 'which is nonzero for a suitable': 0, 'vanishes identically; so': 0, 'the data are linear in these jets': 0, 'hence compact': 0, 'whose datum is': 0, 'for every such direction on every radial block background': 0}
overfull boxes (pt, source lines): []
overfull boxes in the payload lines 2856-2905 of POST appH: []
6568bdcf5f51afcecc49497d348196b3a91af7e6 chapters/appH-microscopic-proofs.tex (1309428 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 563 pages, 4033401 bytes
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
CERT PASS
probe Two hypotheses are added.                                    1
probe which the preceding paragraph does not establish             1
probe the fixed rotation of the matrix index gives the same datum  1
probe a Liouville-type functional in the coordinates of the chart  1
probe have zero integrated first-order data                        1
probe so each carries half of the d-term and their area parts canc 1
probe They do not treat the induced-action side of these data      1
probe the three are independent                                    1
probe which is nonzero for a suitable                              1
probe vanishes identically; so                                     1
probe the data are linear in these jets                            1
probe hence compact                                                1
probe whose datum is                                               1
probe for every such direction on every radial block background    1
probe Problem B remains open and PROGRAMME CONDITIONAL.            13
negative probes: {'Problem B is closed': 0, 'stationarity is derived': 0, 'supplies the required term': 0, 'selects the replica': 0} | controls fired: True | pdf text bytes: 1400133
closer count (PDF): 13 | source count: 13
kit ok -> True | scratch removed: True
CERT215-R2 PASS
```

**Invariants to reproduce by hand:**
- The integrated data and functionals are unchanged from r1.
- On the basis, D[tau] + D[R_ijij] cancels to 0 as a rational function of the eight background symbols.
- Y on the compact construction = -2F^-2 Int v d_3 b = -8192/30625 for F0 = 5/2, b = 3 + x3 + x4^2/2, v as above.

## Decisions Taken

- **Finding 1 route: prove rather than qualify.** I took the review's top avenue, a general-jet symbolic verification. It turns the completed and fixed-state functionals and the (6,2) statements into results on every radial block background, which favours the derivation, and it fits the cap (~30 s wall). I rejected the qualifier-only route: it would leave a sampled premise under the two functionals that matter for (6,2) replica selection.
- **Basis-plus-linearity instead of one fully symbolic run.** A single run with all 64 symbols (8 background + 56 direction) did not finish its curvature stage within the 10-minute cap. Linearity in the direction jet is exact at first order and is stated in the script; I also checked it on an independent random combination.
- **Background symbols.** Only F0, b0 > 0 are assumed; they are the only quantities under square roots. The other six are real symbols of either sign.
- **Finding 2 wording.** I followed the review's corrected snippet, and added d_3 = 0, d_4 = 2v and the display for Y, so that the compact-support claim and the nonvanishing can be checked on the page. The display is used to respect right-margin discipline.
- **Finding 3 wording.** I made the tangential term explicit (¼ ∂_γ ln b ∂_γ(δa/b²), from the item-211 D[E_s] formula) instead of "the tangential term of the preceding paragraph", because that paragraph does not use that name.
- **Finding 4.** Merged into the rewritten closing check sentence, since that sentence had to change for Finding 1 anyway.

## Milestone assessment

Routine. The r2 change makes one sampled ingredient a general-jet identity and corrects a scope error. It derives no critical-path step and closes no missing link.

## Status-label recommendation

- Critical-path list (ch17 completion list and the appH ledger): A, B, C, D1, E, F, G-derived, N.
- Affected label: Problem B only. It stays unchanged (OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL), and no change is recommended.

## Author decision needed

None.

## Remaining open step

As in r1:
- the fixed-volume stationarity of S_D derived from the microscopic dynamics, including the area term and its relation to the emergent metric;
- removal of Assumption dictionary (via A) and of Assumption emergent-op.

Ranked follow-ups, derivation-first (review-r1 avenue 1 is now done):
1. **Matrix-side replica selection at (6,2).** Dirac gluing and contact content decide between 0 and -4Y on these tensor directions. This is gated on the fermion replica gluing and on A. What transfers: the exact target values and the contact split, now valid on every radial block background.
2. **Removing H1.** This needs the connection-sector reduced density matrix along P-breaking directions on nonconstant b. Alternatively, a P-preserving direction with D[X] != 0.
3. **The induced-action (Wald-type) side of A, Y and Z** at log order.
4. **Non-radial F (the (12) channel), and second order in t.** At second order the squashed-cone k^2 terms enter.

## Special instructions for the gatekeeper

**Must not be asserted:**
- stationarity of S_D;
- replica selection;
- the area term or the emergent metric;
- an analytic derivation of the tau identity. It is a computer-algebra identity over general jets, which is what the payload says ("checked in exact symbolic arithmetic ... with general jets of F and b, on a basis ...").

**Please re-check:**
1. The completeness of the gauge-fixed parametrisation (71 = 140 - 69; injectivity argument in Step 5) and the linearity argument. Off-default: SYM_SEED=<n> with any worker count.
2. That positivity is assumed only for F0 and b0 (header of sym215_r2.py; the six other symbols are real).
3. The sign Y = -2F^-2 Int v d_3 b and d_4 = 2v from d_gamma = sum_i d_i delta omega_{i gamma} (item-211 definition).
4. The payload diff: only the four edits (payload_r1_r2.diff; make215_r2 replaced-wording guards and r1 -> r2 backslash deltas).
