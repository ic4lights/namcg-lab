# Proposal 211-b-nonblock-h2-mixed-firstvar, round 1

## Result

The answer to the target question is yes, and the datum is derived exactly. On the radial block backgrounds of items 165 and 207, the channel weighted by kappa_X has a nonzero first-order Sigma datum along mixed-component directions with delta rho = 0. The datum is exact and covers every such direction. The setting is the item-165 class (Poisson limit, Gaussian order, one loop, alpha = 1, Euclidean section, background Theta^12 = 1/F(r^2), Theta^34 = 1/b(x^3,x^4), Sigma = {x^1 = x^2 = 0}, D[Q] = d/dt[sqrt(G_Sigma) Q] at t = 0 on Sigma). The directions are omega_t = omega_bar + t d(varpi), which are Poisson for every t, so no block-diagonal path is reused. Write delta a = -2b dw34 on Sigma and d_g = sum_i d_i dw_{ig} on Sigma.

1. **kappa_X channel (universal).** For every first-order variation delta omega, closed or not and with or without delta rho = 0:
   D[X] = -D[tr(B_s B^s)] = 2 d_g ln b d_g(delta a / b^2).
   This datum depends on the direction only through delta a.
2. **Scalar channel**, for closed delta omega with delta rho = 0:
   D[E_s] = -4F'(0)F(0)^-3 delta a + (1/4) d_g ln b d_g(delta a/b^2) - (d_4 d_3 b - d_3 d_4 b)/(2F(0)^2).
3. **Mixed components are necessary.** A nonconstant delta a/b^2 along Sigma requires mixed components (from delta rho = 0 together with closedness). An explicit rotation-invariant witness has D[X] = 4 d_3 b / b on Sigma.
4. **Weighted datum.** With the recorded split, the datum is N_tot D[E_s] + kappa_X D[tr BB]. The coefficient of the tangential structure is (N_tot - 8 kappa_X)/4 = (N_s - 6)/4. So kappa_X now enters the first-order datum, which it did not on the item-207 path. At n_D = 0 the coefficient vanishes only at N_s = 6.
5. **Integrated (curvature) form.** Assume compact support on Sigma, and let R_Sigma be the scalar curvature of b^2 delta. Then the integral of D[X] equals the integral of R_Sigma delta a. The integrated kappa_X datum is therefore -kappa_X times the integral of R_Sigma delta a, a quantity of G and the area variation alone. The d-term integrates to -(integral of b curl d), which delta a does not determine. A fixed-area witness has delta a = 0 on Sigma and D[X] = 0, but D[E_s] = -d_3 b / F(0)^2 at the origin.
6. **Constant b.** The item-165/207 proportionality D[E_s] = -4F'F^-3 delta a extends to every closed fixed-volume direction, and D[X] = 0.

Item 207 bounded a class of real-linear mixtures on the block-diagonal path. This result is positive, derivation-grade conditional Sigma-data outside that class, and the item-207 class is not widened. Nothing here closes Problem B. Stationarity of S_D is not addressed, and the result sits inside the item-165 class, which uses Assumption dictionary.

## Target and status

- Problem B (appH `sec:status-B`, L2090-2125, re-read live). Ledger label, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- Missing step (L2116-2125): derive delta S_D = 0 for the allowed fixed-volume variations from the microscopic dynamics. Establish the area contribution and its relation to the emergent metric, without presupposing that metric.
- ch17 L121-137: closure requires fixed-volume variations of the tensor (non-conformal) block from the microscopic action, a map g^(0) -> g, and no pre-existing metric. ch17 L664-665: B is fifth in the critical-path order. ch17 L671-676: a derivation of B that invokes Assumption dictionary is DERIVED only after Problem A. ch17 L707-709: the completion criterion.
- Critical-path set re-derived (ch17 L650-676 together with the ledger): A, B, C, D1, E, F, G-derived and N. H, I and J are optional. This matches the dispatch; no discrepancy found.
- Edge `B.nonblock-h2-mixed-firstvar`. Sources: review-207-r2, Open avenues item 1; review-165-r2, avenue (ii). The frontier entry is used as a pointer only.
- Classification of the output: PROGRAMME-CONDITIONAL. It sits inside the item-165 class, and the wedge uses Assumption dictionary. Nothing is DERIVED for Problem B.

## Source reading

Digest + targeted reads. The digest reported DIGEST CURRENT, dirty-chapters: yes; per memory, --check is vacuous on this dirty tree, so the PRE pin was re-hashed instead: b866cbb4, 1,267,609 B, re-hashed again after the usage-limit interruption. Passages read in full:
- appH Problem B ledger and Missing step (L2090-2148).
- Paragraphs at L2305-2323 (content dependence), L2355-2380 (order Lambda^2, Noether coefficient), L2552-2707 (165 modular flow, rotation-covariant directions, Dirichlet-to-Neumann, Gauss-law edge, edge integral, 165 Sigma-data, 207 sector mixtures) and the opening of L2707 (Nearest published statements).
- appH L4790-4830 (Presentation A) and L4988-4993 (X as a torsion invariant).
- ch17 L121-137, L647-676 and L700-712.
- Reviews 207-r2 and 165-r2; ledger ## 207; frontier entries (pointers only); SME scout 20261213-0239 (leads only: no route bears on mixed directions, nothing used).

No full scan was done. None is required: this is an insert-only conditional paragraph with no definition, assumption, scope or status edit, and ordinal 135 is not a 3(a) ordinal.

## Research and reasoning

**Conventions** (shared with the manuscript and with geom207.py): omega_bar_12 = -F, omega_bar_34 = -b, G = omega eta omega^T (eta = delta), G^-1 = Theta^T Theta, rho = Pf omega = Fb, sqrt G = rho^2. The manuscript's statement at L2581 is that delta rho = 0 iff theta_1 dw12 + theta_2 dw34 = 0, and that the area density changes by -2 dw34/theta_2. Both match the conventions here, since theta_1 = 1/F and theta_2 = 1/b.

**Derivation of (X).** At Sigma the background has d_i Theta_bar^12 proportional to x^i, which is 0 on Sigma, and d_g Theta_bar^12 = 0. The only nonzero first derivatives are therefore d_g Theta_bar^34 = -d_g b / b^2. X = sum (d_r Theta^mn)^2 is quadratic, so its first variation at Sigma is 4 d_g Theta_bar^34 d_g delta Theta^34. Since Theta_bar is block-diagonal, delta Theta = -Theta_bar delta omega Theta_bar gives delta Theta^34 = b^-2 dw34 exactly, for any delta omega. Also delta(G_{gg'}) on Sigma = -2b dw34 delta_{gg'}, because the mixed products are second order. So sqrt(G_Sigma) X = 2|d ln B|^2 with 1/B = Theta^34, and D[X] = 4 d ln b . d q with q = -dw34/b = delta a/(2b^2). The identity tr BB = -X is identical: Theta G Theta^T = (Theta omega)(Theta omega)^T = 1, which holds for every nondegenerate bivector. Neither closedness nor delta rho enters.

**Derivation of (E).** With delta rho = 0 we have delta sqrt G = 0, and on Sigma the derivatives satisfy d_i ln rho = 0, d_i d_j ln rho = 2(F'/F) delta_ij and d_i d_g ln rho = 0. Then:
- delta E_s = -1/2 rho^-2 d_m(rho^2 delta G^{mn} d_n ln rho) + 1/4 delta G^{mn} d ln rho d ln rho.
- delta rho = 0 gives dw12 = F q, hence delta G_ij = -2F^2 q delta_ij and delta G_{gg'} = 2b^2 q delta_{gg'}.
- The mixed part enters only through d_i delta G^{ig} = -F^-2 b^-2 (omega_bar_{gh} d_h - F^2 d_g q). Here the closedness component (1,2,g) turns sum_ij omega_bar_ij d_i dw_{gj} into -F^2 d_g q.
- Collecting terms with Ebar_s = -2(F'/F)F^-2 - (1/2)b^-2 Lap ln b + (1/4)b^-2 |d ln b|^2 and delta sqrt(G_Sigma) = 2b^2 q, the Lap ln b and |d ln b|^2 terms cancel. The result is D[E_s] = (1/2)F^-2 omega_bar_{gh} d_h d_g ln b + (1/2) d ln b . d q - 8(F'/F)F^-2 b^2 q, which is formula (E).
- Check: setting q = -Q constant and d = 0 recovers the item-207 value -4F'F^-3 delta a.

**Necessity of mixed components.** On Sigma, delta rho = 0 forces dw12 = F(0) delta a/(2b^2). If d_g(delta a/b^2) is nonzero, then d_g dw12 is nonzero. The closedness identity d_g dw12 = d_2 dw_{1g} - d_1 dw_{2g} then requires mixed components. The data at Sigma never use the mixed components on Sigma itself. They use only the divergence d_g and the curl, and the curl is fixed by d_g dw12.

**Witness.** varpi = A(x^1 dx^2 - x^2 dx^1) + B_4 dx^4, with A = x^3 (2r^2)^-1 integral_0^{r^2} F and d_3 B_4 = -b x^3. Using the item-L2581 formulas, dw12 = 2 d_s(sA) = x^3 F and dw34 = -b x^3, so delta Pf = 0 identically. The mixed components are -(Jx)^i d_g A, which are nonzero, and d_g = 0. Then delta a/b^2 = 2x^3, and D[X] = 4 d_3 b/b on Sigma.

**Integrated forms.** First, 2 d ln b . d u = div(2u d ln b) + delta a R_Sigma, with u = delta a/b^2 and R_Sigma = -2 b^-2 Lap ln b. Second, J_t = div(.) - b curl d. Both are exact identities (V7). Since Sigma is totally geodesic in the background (G_{gg'} does not depend on x^i), R_Sigma is the Gauss-equation intrinsic curvature. This is recorded only as a reading.

**What was checked against the hypotheses.**
- The pointwise data are rotation invariant (V3). This agrees with the item-165 rotation-average statement for the insertion.
- Formula (X) needs radiality: it fails for F += x1/3, which is the same control that item 207 used as V5.
- Formula (E) needs delta rho = 0 and closedness. Removing either makes it fail (V2).
- For constant b the item-165 proportionality extends (V5).
- The fields satisfy the manuscript's Weitzenboeck identity E_s = R/4 + TT/16 + TT'/8, and TT = X, at orders t^0 and t^1 (V6).

**Comparison with the original target.** Avenue 1 asked whether a mixed or x^3-dependent direction gives the kappa_X channel a nonzero first-order Sigma datum, and to derive it if so. That is now answered and derived. It does not reach delta S_D = 0, because only the endomorphism part of the log-order Sigma functional is treated. For directions that break the reflection P, the replica of the connection sector is not established (paragraphs L2581/L2603, constant background). The scoping sentence says this explicitly.

**Hypotheses the result depends on, and what relaxes each.**
- Radial F: a non-radial background adds a (12)-channel; that avenue is open.
- Endomorphism part only: the full log-order functional is open (edge avenue B.nonblock-h2-constq-logorder-functional, now with mixed directions).
- n_D = 0 for the weights: the Dirac gluing avenue is gated on A / EE.
- First order: second order is open.
- P-breaking directions for the connection sector: the reduced density matrix with the doubling prescription of L2603 on nonconstant backgrounds is open.

**Literature:** none cited and none needed. The SME scout routes were read; none bears on this computation.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | (X): D[X] = -D[tr BB] = 2 d ln b . d(delta a/b^2) for every first-order delta omega, on radial block backgrounds | established (analytic derivation; exact symbolic check for a general cubic varpi and general jets; 12 off-default rational samples), conditional on the item-165 class |
| C2 | (E) formula for closed fixed-volume directions | established (same), conditional |
| C3 | nonconstant delta a/b^2 needs mixed components; witness with D[X] = 4 d_3 b/b | established |
| C4 | weighted datum, tangential coefficient (N_tot - 8kappa_X)/4 = (N_s-6)/4; kappa_X enters | established algebra on the recorded split; n_D > 0 is formal (Dirac gluing caveat) |
| C5 | integrated forms: -kappa_X integral R_Sigma delta a; d-term = -integral b curl d; fixed-area witness | established (exact identities; witness exact) |
| C6 | constant b: the item-165 proportionality extends to all closed fixed-volume directions | established, conditional |
| C7 | rotation invariance of the data | established (exact) |
| - | these data are the first-order variation of the log-order entropy of the connection sector along P-breaking directions | NOT claimed; unresolved (reflection caveat) |
| - | any stationarity of S_D or the area term | unresolved; not addressed |

## Proposed changes

**File** `chapters/appH-microscopic-proofs.tex`. This is an insert-only change: one new paragraph in the Problem B section.

**Anchor** (unique, two-line; PRE L2707):
```
\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}
The nearest published analogues compute entanglement
```
- The heading line alone occurs once and the two-line form occurs once. It is preceded by the item-207 paragraph, whose closer is "...and they say nothing about stationarity of \(S_D\). Problem~B remains open and PROGRAMME CONDITIONAL." followed by a CRLF blank line.
- Choice: the new paragraph continues the item-165 -> item-207 sequence and uses its notation D, so it belongs directly after item 207, as item 207 was placed after item 165.
- The Missing-step anchor was rejected. It sits before the B-specific paragraphs, and the bare `\paragraph{Missing step.}` occurs 9 times.
- Nothing is replaced and all existing text stays.

**Closer:** the existing B form "Problem~B remains open and PROGRAMME CONDITIONAL." is used once. The count goes from 11 to 12; the PROGRAMME CONDITIONAL token appears only inside that sentence. No status, priority or completion label is changed.

**Labels referenced:** `ass:dictionary` (ch03:346), `ass:emergent-op` (ch08:288) and `ass:EE` (ch06:71), all verified with label_index. The paragraph adds no new labels and no citations.

```latex
\paragraph{Mixed-component directions with \(\delta\rho=0\) about radial block backgrounds and the weight \(\kappa_X\) (conditional; not closure).}
Keep the Poisson limit, the Gaussian order, one loop, \(\alpha=1\), the Euclidean section, the radial block background \(\Theta^{12}=1/F(r^2)\), \(\Theta^{34}=1/b(x^3,x^4)\) with \(\Sigma=\{x^1=x^2=0\}\), and the notation \(\mathsf D\) of the preceding paragraph, but vary along \(\omega_t=\bar\omega+t\,\mathrm d\varpi\) with \(\varpi\) a smooth one-form, as in the paragraph on rotation-covariant directions with \(\delta\rho=0\). Then \(\Theta_t\) is a Poisson bivector for every \(t\), and no block-diagonal path is used. To first order \(\delta\rho=0\) if and only if \(b\,\delta\omega_{12}+F\,\delta\omega_{34}=0\), and the area density changes by \(\delta a=-2b\,\delta\omega_{34}\) on \(\Sigma\). Write \(d_\gamma=\sum_{i=1,2}\partial_i\delta\omega_{i\gamma}\) on \(\Sigma\), for \(\gamma=3,4\), and sum repeated indices \(\gamma\) with the flat metric \(\delta\).

\emph{The channel weighted by \(\kappa_X\).} At \(\Sigma\) the only nonzero first derivatives of \(\bar\Theta\) are \(\partial_\gamma\bar\Theta^{34}\), since \(F\) is radial, and \(\delta\Theta^{34}=b^{-2}\delta\omega_{34}\). Hence \(\sqrt{G_\Sigma}\,X=2\,\partial_\gamma\ln b\,\partial_\gamma\ln b\) on the background, and for every first-order variation \(\delta\omega\), closed or not and with or without \(\delta\rho=0\),
\[
  \mathsf D[X]=-\mathsf D[\operatorname{tr}(B_\sigma B^\sigma)]=2\,\partial_\gamma\ln b\;\partial_\gamma\bigl(\delta a/b^2\bigr).
\]
This datum is a function of \(\delta a\) alone. It vanishes on the paths of the two preceding paragraphs, where \(\delta a/b^2=-2Q(0)\) is constant on \(\Sigma\). With \(\delta\rho=0\), on \(\Sigma\) one has \(\delta\omega_{12}=F(0)\,\delta a/(2b^2)\), and closedness gives
\[
  \partial_\gamma\delta\omega_{12}=\partial_2\delta\omega_{1\gamma}-\partial_1\delta\omega_{2\gamma}.
\]
A nonconstant \(\delta a/b^2\) along \(\Sigma\) therefore needs mixed components. An example is
\[
  \varpi=A\,(x^1\mathrm dx^2-x^2\mathrm dx^1)+B_4\,\mathrm dx^4,\qquad
  A=\frac{x^3}{2r^2}\int_0^{r^2}\!F(s)\,\mathrm ds,\qquad \partial_3B_4=-b\,x^3 .
\]
For this direction \(\delta\rho=0\) holds exactly, \(\delta\omega_{i\gamma}\neq0\), \(d_\gamma=0\), and \(\mathsf D[X]=4\,\partial_3b/b\) on \(\Sigma\).

\emph{The scalar channel.} For closed \(\delta\omega\) with \(\delta\rho=0\),
\[
  \mathsf D[E_s]=-4F'(0)F(0)^{-3}\,\delta a+\tfrac14\,\partial_\gamma\ln b\;\partial_\gamma\bigl(\delta a/b^2\bigr)-\frac{d_4\,\partial_3b-d_3\,\partial_4b}{2F(0)^2}.
\]
The data \(d_\gamma\) are not fixed by \(\delta a\). The direction obtained from \(\varpi=\tfrac12r^2(1+x^3)\,\mathrm dx^4\) by adding to \(\varpi_2\) the terms that restore \(\delta\rho=0\) has \(\delta a=0\) on \(\Sigma\) and \(\mathsf D[X]=0\), but \(\mathsf D[E_s]=-\partial_3b/F(0)^2\) at the origin. For constant \(b\) both extra terms vanish. The proportionality \(\mathsf D[E_s]=-4F'(0)F(0)^{-3}\delta a\) of the preceding paragraph then holds for every closed direction with \(\delta\rho=0\), and \(\mathsf D[X]=0\).

\emph{Weighted datum.} With the split of the weighted sum recorded in the preceding paragraph,
\[
  \mathsf D\Bigl[\sum_iw_i\operatorname{tr}E_i\Bigr]=-4N_{\mathrm{tot}}\frac{F'(0)}{F(0)^3}\,\delta a+\frac{N_{\mathrm{tot}}-8\kappa_X}{4}\,\partial_\gamma\ln b\;\partial_\gamma\bigl(\delta a/b^2\bigr)-N_{\mathrm{tot}}\,\frac{d_4\,\partial_3b-d_3\,\partial_4b}{2F(0)^2},
\]
so \(\kappa_X\) enters the first-order datum along these directions, unlike along the path of the preceding paragraph. Since \(N_{\mathrm{tot}}-8\kappa_X=N_s-6\), the coefficient of the middle term at \(n_D=0\) is \((N_s-6)/4\), which vanishes only at \(N_s=6\). For \(\delta a\) and \(d_\gamma\) with compact support in \(\Sigma\), let \(R_\Sigma=-2b^{-2}\partial_\gamma\partial_\gamma\ln b\) be the scalar curvature of the induced metric \(b^2\delta\). Then
\[
  \int_\Sigma\mathsf D[X]\,\mathrm d^2x=\int_\Sigma R_\Sigma\,\delta a\,\mathrm d^2x,\qquad
  \int_\Sigma\bigl(d_4\,\partial_3b-d_3\,\partial_4b\bigr)\,\mathrm d^2x=-\int_\Sigma b\,\bigl(\partial_3d_4-\partial_4d_3\bigr)\,\mathrm d^2x .
\]
So the integrated datum of the channel weighted by \(\kappa_X\) is \(-\kappa_X\int_\Sigma R_\Sigma\,\delta a\,\mathrm d^2x\), a quantity of the metric \(G\) and the area variation alone. The middle term integrates to \(\tfrac18(N_s-6)\int_\Sigma R_\Sigma\,\delta a\,\mathrm d^2x\) at \(n_D=0\). The data are invariant under the rotation about \(\Sigma\) of the chart and the matrix index together, so they depend on a direction only through its rotation average. The two displayed pointwise formulas were checked in exact symbolic arithmetic at a point of \(\Sigma\), for a general cubic \(\varpi\) with \(\delta\rho=0\) imposed and general jets of \(F\) and \(b\), and at sampled rational backgrounds. The checks also show that the formula for \(E_s\) fails without \(\delta\rho=0\) or closedness, and that both formulas fail on a non-radial background.

These statements are for the Poisson limit, the Gaussian order, one loop, \(\alpha=1\), radial block backgrounds, first order in \(t\) on \(\Sigma\), and the endomorphism part of the \(\Sigma\)-data. The statements about the replica weights are for \(n_D=0\), because for Dirac fields the coefficient with which \(\operatorname{tr}E_f\) enters depends on the gluing. For directions that break the reflection of the slice, the integral over the background is not established as the reduced density matrix of the connection sector, as in the paragraph on rotation-covariant directions with \(\delta\rho=0\) and the paragraph on Dirichlet-to-Neumann data about constant \(\bar\Theta\). These statements do not treat the other terms of the logarithmic coefficient, non-radial backgrounds, second order in \(t\), the Lorentzian section or the emergent metric. The wedge is a region of the chart of the Poisson limit, which uses Assumption~\ref{ass:dictionary}, and its identification with a region of the emergent spacetime uses Assumption~\ref{ass:emergent-op}. They say nothing about stationarity of \(S_D\) and do not derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```
(The block above is the LF source `payload_src_r1.tex`, sha1 42c2ae4e…, byte-identical to the file. The file is authoritative.)

**Stale passages elsewhere:** none were found. The item-165 and item-207 scope sentences list "mixed-component directions" as untreated. They remain true for those paragraphs, and the new paragraph treats the directions separately, so no edit is proposed. The integrator should not touch them.

## Verification scripts

All scripts are in `proposals/211-b-nonblock-h2-mixed-firstvar/` and are run from that folder. Each run took less than 5 minutes.

| Script (sha1) | Checks | Re-run | Expected invariant |
|---|---|---|---|
| `jet211.py` (bebefc55) | jet machinery: truncated (x-degree <= 2, t-degree <= 1) exact rings; omega Theta = 1 and G G^-1 = 1 asserted | (imported) | - |
| `verify211_sym.py` (ca9eaf6b) | general cubic varpi with all coefficients symbolic and delta rho = 0 solved through x-degree 2, plus symbolic background F0 + F1 r^2 and b 2-jet; checks delta a, (X), tr BB = -X and (E) exactly at the origin; 3 perturbation controls | `python verify211_sym.py` (about 145 s) | `delta a ... True`, `(X) ... True \| D[trBB] = -D[X]: True`, `(E) ... True`, `controls ... [True, True, True]`, `VERIFY211-SYM PASS` |
| `verify211.py` (4ac039dd) | V1: 4 off-default backgrounds x 3 seeds. V2: teeth (no delta rho, non-closed, non-radial). V3: rotation. V4: witnesses (mixed-needed, fixed-area). V5: constant b. V6: Weitzenboeck. V7: integrated identities and the R_Sigma check against an explicit Ricci computation. V8: (N_s-6)/4 | `python verify211.py` (about 12 s) | `CONTROLS fired=22 dead=0`, `VERIFY211 PASS (PASS=39 FAIL=0)`; witness `D[X] = 4 b3/b0 = 2` (bg 0) and `-32/9` (bg 1); fixed-area `D[E_s] = -1/2`, `16/75` |
| `make211_r1.py` (0b9855e7) | kit selftest; PRE pin; anchor uniqueness and position after item 207; CRLF re-derivation; escape survival (CTRL rho -> CR); 24 command counts, `\rho` = 12, no control bytes; 14 content pins; overclaim (CTRL); label (CTRL); kit guards and 22 CTRL-FIRED; anchor, blank-line and idempotence CTRLs; insert-only | `python make211_r1.py` | `PRE b866cbb4… 1267609`, `INS 744236a0… 6320 B CRLF=37`, `POST 43472185… 1273929 B`, `B closer 11 -> 12`, 22 `CTRL-FIRED` lines |
| `test_pins_r1.py` (35671c14) | PRE/SRC/POST/INS pins, insert-only, position, closer count, mutation CTRLs | `python test_pins_r1.py` | `ALL PINS VERIFIED` |
| `cert211_r1.py` (a74ca1ef) | out-of-repo pdflatex/bibtex certificate of POST; probes; negative probes; diff --check | `python cert211_r1.py` | `CERT PASS`; `Output written: 555 pages`; `Overfull hbox: total 1, > 2.0pt 0, max 0.220pt`; undefined/multiply 0; all 8 new probes 1; `own closer ... in PDF: 1`; `CERT211-R1 PASS` |

**Pins:**
- PRE `b866cbb4acd54416dc0033e81e6f5e2d98f4e978` (1,267,609 B).
- SRC `42c2ae4e6690cb8f3b1d886a2071e5931c87ef8a` (6,282 B, LF).
- INS `744236a0402f804e9dc61155ec0f5649b534b372` (6,320 B, 37 CRLF, ends with CRLF CRLF).
- POST `434721857bd11454da5687fd33833e85ca4d281c` (1,273,929 B = PRE + INS).
- Anchor at PRE L2707; payload at POST L2707-2743.

**Cert notes:**
- Pages go from 553 (live PRE, the item-210 POST) to 555.
- The single overfull box (0.22 pt) is below the 2 pt threshold.
- The PDF-text count of "Problem B remains open and PROGRAMME CONDITIONAL." is 11, against 12 in the source. I diagnosed this: "Problem B remains" occurs 12 times in the PDF text, and one existing closer is split by hyphenation in the extracted text. The new closer is present (own-closer regex = 1).

**Drafting incident (disclosed):** Python string edits twice ate backslashes in the payload source, turning `\rho` into CR and `\bar` into 0x08. Both were caught, by a byte check and by the generator's control-byte guard, and repaired byte-exactly. The generator now carries explicit guards and a positive control for exactly this failure.

## Decisions Taken

- **Direction framing.** I used the exact Poisson family omega_bar + t d(varpi), as at L2581, rather than any block-diagonal path, so the frontier hazard does not arise. The N_134 sign is never used, because closedness of omega_t is exact.
- **Anchor.** I placed the paragraph after item 207, before the Nearest-published paragraph, rather than before the Missing step, for continuity of notation and because the Missing-step heading is not unique.
- **Headline.** The headline is the positive datum (C1-C5). The fixed-area witness and the formula-failure controls are recorded as scope, not as a new no-go headline.
- **Dirac weights.** These stay at n_D = 0, as item 207 recorded. The (N_s-6) identity for every n_D is stated only as algebra of the recorded split ("Since N_tot - 8 kappa_X = N_s - 6"), together with the explicit gluing caveat.
- **Curvature reading.** It is stated only as an integrated identity, with no claim of a Wald- or entropy-level interpretation.

## Milestone assessment

This package is routine. It is positive, derivation-grade conditional data for an object that the B Missing step consumes: the first-order log-order Sigma-data along fixed-volume tensor-block directions. It does not derive a critical-path step and does not close a missing link.

## Status-label recommendation

The critical path is A, B, C, D1, E, F, G-derived and N (ch17 L650-676 together with the ledger). The affected label is Problem B, which stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No change is recommended.

## Author decision needed

None.

## Remaining open step

The original target is not reached. Closing it still needs:
- delta S_D = 0 for fixed-volume tensor-block variations, derived from the microscopic action, with the area term and the map to the emergent metric (Missing step);
- Problem A, for DERIVED status.

Next work that this package makes concrete, ranked derivation-first:
1. **The complete first-order log-order Sigma functional along these mixed directions:** Sigma curvature, bundle curvature, edge and holonomy terms, and the conical delta. The test is whether the full kappa_X-weighted part stays proportional to the integral of R_Sigma delta a, and whether the d-term cancels against other terms. This extends B.nonblock-h2-constq-logorder-functional.
2. **The reduced density matrix of the connection sector for P-breaking directions on nonconstant backgrounds:** the doubling prescription of L2603, now with a non-fibre-diagonal heat kernel.
3. **Non-radial backgrounds**, where a (12)-channel enters D[X] (V2 teeth).
4. **Dirac weights per gluing**, which are gated on A / Assumption EE.
5. **Second order in t.**

What transfers to Problem A or to item 2: nothing directly. The formulas are chart-level data inside the Assumption-dictionary class.

## Special instructions for the gatekeeper

- **Re-derive (X) and (E) by hand from the conventions above.** The load-bearing steps are:
  - delta Theta^34 = b^-2 dw34 for any delta omega;
  - the closedness step that gives -F^2 d_g q;
  - the cancellation of the Lap ln b and |d ln b|^2 terms in D[E_s].
- **Run at off-default values.** verify211.py uses 4 off-default backgrounds. Please also change `BGS` and the `rng` seed and re-run.
- **Do not let the text assert any of the following:**
  - that the D-data are the first-order entropy variation of the connection sector along P-breaking directions;
  - that kappa_X "supplies" any required term;
  - any stationarity;
  - that N_s = 6 is selected by anything.
- **The (N_s-6)/4 coefficient** is algebra of the recorded split only. Check that it is stated at n_D = 0, with the gluing caveat for n_D > 0.
- **Check that the item-207 bounded class is not widened or contradicted.** That class is the block-diagonal path, where D[X] = 0 because delta a/b^2 is constant on Sigma, and the new paragraph states exactly this.
- **Re-hash PRE before relying on anchors.** The tree is permanently dirty.
