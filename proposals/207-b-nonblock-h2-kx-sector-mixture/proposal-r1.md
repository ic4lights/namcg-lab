# Proposal 207-b-nonblock-h2-kx-sector-mixture, round 1

## Result

Edge `B.nonblock-h2-kx-sector-mixture` is answered from manuscript-recorded structure, with no imported admissibility criterion. All statements hold on the item-165 class: Poisson limit, Gaussian order, one loop, alpha = 1, block class, first order in t on Sigma along f_t = F(1+tQ), b_t = b(1-tQ). Write D[E] = d/dt[sqrt(G_Sigma) E] at t = 0 and delta a = -2Q(0)b^2.

1. **Two channels (exact, for every bivector).** We have tr E_v = 4E_s + tr(B_s B^s) and tr E_f = 4E_s + tr(beta_s beta^s), with tr(beta beta) = (1/2) tr(B B). With the recorded replica weights (scalars 1, connection 1, ghosts -2, Dirac -1):
   sum_i w_i tr E_i = N_w E_s + kappa_X tr(B_s B^s),
   where N_w = sum_i w_i tr I_i = N_s + 2 - 4n_D and kappa_X = 1 - n_D/2. Every sector mixture therefore lies in the span of two channels: the per-component E_s channel and the kappa_X (tr BB = -X) channel.
2. **First-order data (exact, general two-jets; independently checked by finite differences).** D[E_s] = -4F'(0)F(0)^-3 delta a and D[tr BB] = D[X] = 0. Hence D[tr E_v] = D[tr E_f] = 4 D[E_s]. **The recorded -16 vs -4 spread is exactly the fibre trace 4.** Per fibre component, all sectors carry the same datum. The mechanism is a scaling one. On Sigma the path rescales b by the constant 1 - tQ(0), under which sqrt(G_Sigma) X is invariant. The datum comes from the f_t^-2 factor of the (1,2)-block of G^-1 in Box_G ln rho. All these data depend on Q only through Q(0), so they coincide with those of the constant-Q path, which is Poisson for all t. **This defuses the frontier hazard** ("path Poisson only at t = 0 unless Q' = 0") for the endomorphism data.
3. **Mixture theorem (answers the edge).** D[a tr E_v + c E_s] = -4(4a+c)F'(0)F(0)^-3 delta a. For F'(0) != 0 it cancels iff c = -4a, i.e. iff the mixture is a pure multiple of the kappa_X channel. **kappa_X enters the first-order datum of no mixture.** The admissibility-class question therefore reduces to a single number, the mixture's coefficient of E_s.
   - The replica functional's own weights give D[sum w tr E] = -4 N_w F'(0)F(0)^-3 delta a.
   - For n_D = 0 we have N_w = N_tot = N_s + 2 >= 2, so this is nonzero for every content.
   - Cancellation requires N_w = 0, which at a common proper-time limit also removes the Lambda^2 area term. That term is proportional to the same weighted fibre trace.
   - The recorded sector-by-sector entropy = induced-coefficient equality (Q_s = 0 contact terms) is linear in the weights and selects no other mixture.
4. **Curvature reading (positive, derivation-grade datum).** D[R_G] = 8b^2(F(0)Q'(0) + 4F'(0)Q(0))F(0)^-3. On the constant-Q (Poisson) path, D[E_s] = (1/4) D[R_G]. The weighted first-order endomorphism datum is therefore (N_w/4) D[sqrt(G_Sigma) R_G], a quantity of the metric G alone, with the same content factor that multiplies the area term. This agrees with the manuscript's Weitzenboeck identity E_s = R/4 + TT/16 + TT'/8, which I verified on Sigma at t = 0. Its torsion terms are first-order silent. Its first-order residue is -2b^2 Q'(0)F(0)^-2, which is exactly the non-Poisson direction. In the torsion presentation (Q_s = 1/4), the smooth endomorphism E_s - R/4 has zero first-order datum. The whole datum then sits in the curvature term that carries the Susskind-Uglum contact term.

What is **not** established:
- any stationarity of S_D;
- the other log-order Sigma terms (Sigma curvature, bundle curvature, edge, holonomy);
- the log-order treatment of the conical delta of R_G;
- Dirac replica weights, which depend on the gluing;
- mixed-component directions;
- the emergent metric.

Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

- **Problem.** B, replica Ward identity (`\section{Problem B: replica Ward identity}`, `sec:status-B`, appH L1938). Verbatim ledger (L1941-1943): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Missing step** (L1964-1974). Derive delta S_D = 0 for the allowed fixed-volume variations from the microscopic dynamics. Establish the area contribution and its relation to the emergent metric without presupposing that metric.
- **Chapter 17.** ch17 L121-136: closure requires fixed-volume variations of the non-conformal tensor block from the microscopic action, a map g^(0) -> g, and no pre-existing metric. ch17 L664-665 (B in the full-GR list) and L707-710 (B is a lemma: ass:EE no longer an assumption, non-conformal block, no ass:dictionary).
- **Consistency.** Ledger and Chapter 17 agree (OPEN, CRITICAL PATH). No discrepancy found.
- **Original target.** Fixed-volume tensor-block stationarity from the matrix action.
- **This edge.** Frontier L2656-2669, rank 10, untried. The 165 path is itself a fixed-volume (delta rho = 0 to all orders), traceless, non-conformal tensor-block variation, so it lies inside B's variation class.
- **Dependencies.** ass:dictionary and ass:emergent-op, through the Poisson-limit chart and the identification of G (recorded in the locality paragraph scope). Problem A is upstream for content, gluing and weights (per the fermionic-content paragraph).
- **Classification.** PROGRAMME-CONDITIONAL. Nothing here is DERIVED for Problem B.

## Source reading

Digest + targeted reads, not a full scan. The payload changes no definition, assumption, scope or status passage; it is insert-only. Digest dirty flag: per dispatch, working-tree files were read directly. Read in full:
- appH: L1938-1974 (B ledger and Missing step); L2039-2058 (replica cone coefficient, contact term, Weitzenboeck/torsion dependence); L2085-2089 (fermionic content: O_f, beta, weights, kappa_X, gluings); L2479-2498 (locality comparators, 163 edge-integral paragraph); L2500-2508 (item-165 paragraph and the next heading); L4650-4672 (connection-sector operator, ghost operator, X).
- Grep hits for kappa_X (L2154, L2193).
- ch17: L121-136, L660-668, L705-710.
- Prior work: proposals/165 review-r1.md and review-r2.md; 165 `sector_165_r2.out`.
- Frontier: L2656-2669 and the hazard lines 205, 2671 and 2679 (targeted grep only).
- Ledger: `## 165` header (L3244) and the 204-206 headers.
- `reports/sme-scout-20261213-0239.md`: section 3 Route 1 and section 5.

No unreadable files.

## Research and reasoning

**Setting.** Euclidean eta = delta and omega = Theta^-1. The coframe is e^A_mu = omega_{mu A}, so G = omega omega^T = diag(f^2, f^2, b^2, b^2) and sqrt G = rho^2 with rho = f b. The induced density on Sigma = {x1 = x2 = 0} is sqrt(G_Sigma) = b^2. On the path, f_t = F(r^2)(1+tQ(r^2)) and b_t = b(x3,x4)(1-tQ(r^2)), so rho_t = Fb(1-t^2Q^2) exactly.

**(i) Channel identities (algebraic).**
- *Connection sector* (appH L4656-4668). omega_s = -1/2 d_s ln rho 1 + B_s and E = nabla_s omega^s + omega_s omega^s, with the fibre index internal.
  - tr B^s = Theta^{rs} d_r Theta^{mu mu} = 0 for every bivector, so the cross term drops.
  - This gives tr E_v = -2 Box ln rho + |d ln rho|^2 + tr(B B) = 4E_s + tr(B B). No Poisson property is used.
- *Dirac sector* (L2085). beta^s = 1/4 gamma^{mn} Theta^{rs} d_r Theta_{mn} and tr gamma^{mn} = 0, so tr E_f = 4E_s + tr(beta beta). With tr(gamma^{mn} gamma^{ab}) = -4(d^{ma}d^{nb} - d^{mb}d^{na}) (checked with explicit Euclidean gammas), tr(beta beta) = (1/16)(-8) G_{st} sum_{mn} B^s_{mn} B^t_{mn}. Antisymmetry gives B^t_{nm} = -B^t_{mn}, so tr(B B) = -G_{st} sum B^s_{mn} B^t_{mn}. Hence tr(beta beta) = (1/2) tr(B B) for every bivector.
  - Consistency check against L2085: "tr beta beta = -X/2 (vector value -X)" and sqrt|G| tr(R/6 - E_f) = (4/6) rho R + (1/2) rho^2 X both follow.
- *Weights.* Scalars 1 with E_s, connection 1 (tr I = 4), ghosts -2 (operator -O_s = D_mu D^mu; per component E_s, consistent with "with the ghosts the connection sector contributes (2/6) rho R + rho^2 X", L4668), Dirac -1 (four components).
  - Weighted sum: N_s E_s + 4E_s + tr BB - 2E_s - n_D(4E_s + tr BB/2) = (N_s + 2 - 4n_D) E_s + (1 - n_D/2) tr BB.
  - The coefficient 1 - n_D/2 is exactly the recorded kappa_X ("vector 1, each Dirac field -1/2", L2193).

**(ii) First-order data, by hand.**
- *First order in t on Sigma.* ln rho is unchanged. The (1,2)-derivatives of Theta vanish at r = 0 (F radial; d_{1,2} Q = 2x Q' -> 0). On Sigma the path acts on the (3,4)-block as the constant rescaling b -> (1 - tQ(0)) b.
- *X channel.* Its density on Sigma comes only from d_{3,4} Theta^{34} ~ lambda^-1. Hence X ~ lambda^-2, and tr(BB) ~ G_33 (lambda^-2)^2 ~ lambda^-2. With sqrt(G_Sigma) ~ lambda^2, sqrt(G_Sigma) X is invariant, so D[X] = D[tr BB] = 0.
- *E_s.* The (3,4)-part of E_s scales like b^-2 and is also invariant. The (1,2)-part at r = 0 is -1/2 f^-2 Delta_{12} ln F = -2F'(0)/F(0)^3 (2D Laplacian of ln(F0 + F1 r^2) at 0 is 4F1/F0); the gradient terms vanish at the centre. With sqrt(G_Sigma) f_t^-2 = b^2 F^-2 (1 - 4tQ(0)) + O(t^2):
  D[E_s] = -4Q(0) b^2 (-2F'(0)/F(0)^3) = 8Q b^2 F'(0)/F(0)^3 = -4F'(0)F(0)^-3 delta a.
  This reproduces the item-165 scalar value.
- *Spread.* Since tr E_v = 4E_s + tr BB and D[tr BB] = 0, D[tr E_v] = 4 D[E_s] = -16F'(0)F(0)^-3 delta a. This reproduces the item-165 connection value, so the spread is the fibre count.
- *Q-dependence.* Only Q(0) enters. The data equal those of the constant-Q path, where f_t depends on (x1,x2) and b_t on (x3,x4) for all t, so the bivector is Poisson (Schouten bracket = 0; verify207 V4).
- *Item-165 review consistency.* The review (r2, Checks) already noted 4 x (-4) = -16 as a consistency of the recorded pair. What is new here:
  - the scaling mechanism;
  - the Dirac channel;
  - the mixture theorem and the replica-weight consequence;
  - the Q(0)-only property (hazard defused);
  - the curvature reading.

**(iii) Mixtures and admissibility.**
- Any real-linear mixture of the recorded insertions is alpha E_s + beta tr BB, with alpha = 4a + c (+ 4d for Dirac) and beta = a + d/2. Its datum is -4 alpha F'(0)F(0)^-3 delta a, independent of beta. Cancellation therefore holds iff alpha = 0.
- The edge's "-16 vs -4 spread both enables and constrains" resolves to this:
  - the unique cancelling direction is c/a = -4, the fibre trace;
  - it is the pure kappa_X channel;
  - the kappa_X weight is invisible to the first-order datum.
- So no "kappa_X-weighted" supply can change the first-order datum. The two missing ingredients decouple in this class:
  - the index-weighted (2 kappa_X) Sigma term demanded by the locality comparators (L2483-2485);
  - the first-order Sigma datum.
- *Admissibility from manuscript structure.* ln Z_n = 1/2 sum_s w_s int ds s^-1 Tr e^{-s O_s} (L2047) fixes the weights with which tr E_i enters the cone heat trace. For Laplace-type sectors with bounded E on the pulled-back cover, the flat-cone surface term and its relative-order-s endomorphism correction carry tr E with a sector-independent coefficient: "-1/12 (1/n - n) tr E of A_G(Sigma)/4pi" (L2495). So the replica mixture is sum w_i tr E_i, with alpha = N_w.
- *n_D = 0.* N_w = N_s + 2 >= 2, so the datum is nonzero for every content.
- *Dirac content.* The weight of tr E_f at this order depends on the gluing (L2085: antiperiodic vs unrotated periodic give different area coefficients). The payload therefore restricts the replica-weight statement to n_D = 0.
- *Arithmetic remark.* N_w = 0 at (6,2), where kappa_X = 0 too. This is the content for which the common-cutoff area term (A_G/48pi) sum w tr I Lambda^2 also vanishes, so cancellation and loss of the area term go together.

**(iv) Curvature reading.**
- *Ricci datum.* The Ricci scalar of the diagonal G on jets gives D[R_G] = 8b^2(F0 Q'(0) + 4F'(0)Q(0))/F0^3. This is cross-checked against R = -6h^-3 Lap h (conformally flat), against the 2+2 product value at t = 0, and by finite differences.
- *Constant-Q path.* For Q'(0) = 0, D[R_G] = -16F'F^-3 delta a, so D[E_s] = D[R_G]/4.
- *Weitzenboeck split.* The recorded identity E_s = R/4 + TT/16 + TT'/8 (L2055) holds on Sigma at t = 0 in my conventions: T^l_{mn} = e_A^l(d_m e^A_n - d_n e^A_m), first index lowered with G, TT' = T_{lmn}T^{mln}. Both torsion densities are first-order silent by the same scaling argument as X, and TT = X at t = 0.
- *Residue.* The difference of the two sides has first-order datum -2b^2 Q'(0)/F0^2. This is the non-Poisson residue; the Schouten bracket is nonzero at first order exactly when Q'(0) != 0, with components +-2Q'(0)/(F0 b0) at x-degree 1, consistent with the recorded N_134 up to the unadjudicated convention sign. The E_s data do not depend on that sign, since they do not depend on Q'(0) at all.
- *Reading.* The first-order endomorphism datum of the replica-weighted mixture is (N_w/4) D[sqrt(G_Sigma) R_G] on the Poisson members. It is a datum of G alone, weighted by the same content factor as the area term.
- *Torsion presentation* (Q_s = 1/4, L2055). E_{0,s} = E_s - R/4 has zero first-order datum there, so the whole datum sits in the R_G term whose conical delta gives the Susskind-Uglum contact term. This locates the next missing ingredient: the log-order treatment of that contact (avenue 1 below).

**Literature (SME Route 1).**
- *Not used as a premise.* The Susskind-Uglum sector-by-sector criterion is already recorded in the manuscript, at Lambda^2 order in the (G, rho, dTheta) variables, with vanishing contacts (L2053, citing SusskindUglum1994 and Solodukhin2011, both existing bib keys). The payload adds no \cite.
- *Lemma derived here.* That equality is linear in the weights, so it cannot select a mixture.
- *Not independently verified* (not cited, not imported): Larsen-Wilczek hep-th/9506066; Jacobson-Satz arXiv:1212.6824; Casini-Galante-Myers arXiv:1601.00528. The last is relevant for a future fixed-volume equilibrium argument; this package makes no equilibrium claim.
- *Imported vs derived.* Nothing is imported. The SU criterion as an assumption would have been a supplied input; it turned out unnecessary for the edge's question.

**Comparison with the original target.** The edge asked whether an admissible kappa_X mixture can cancel the first-order Sigma datum. Answer:
- no mixture's kappa_X weight affects the datum;
- the replica-weighted mixture cancels only if N_w = 0, which also kills the area term;
- the datum is a G-curvature datum on the Poisson members.

B's target (delta S_D = 0 for fixed-volume tensor-block variations) is not reached. The 165 path is such a variation, but the log-order Sigma functional has terms not treated here, and the first law needs the delta<H> side as well.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | tr E_v = 4E_s + tr BB; tr E_f = 4E_s + tr beta beta; tr beta beta = tr BB/2 (every bivector) | established identity (given the recorded operator forms) |
| C2 | sum w_i tr E_i = N_w E_s + kappa_X tr BB, N_w = N_s + 2 - 4n_D | established identity (recorded weights) |
| C3 | D[E_s] = -4F'F^-3 delta a; D[tr BB] = D[X] = D[TT] = D[TT'] = 0; Q(0)-only dependence | established (exact jets + FD), conditional on the 165 class |
| C4 | D[a tr E_v + c E_s] = -4(4a+c)F'F^-3 delta a; cancel iff c = -4a; kappa_X drops out | established, conditional on the class |
| C5 | replica-weighted datum -4 N_w F'F^-3 delta a, nonzero for every n_D = 0 content | conditional (one loop, flat-cone E-coefficient of L2495, n_D = 0) |
| C6 | SU sector-by-sector equality is linear in weights, selects no mixture | established (from recorded L2047-2053) |
| C7 | D[R_G] formula; D[E_s] = D[R_G]/4 on constant Q; Weitzenboeck residue -2b^2Q'(0)/F0^2 | established, conditional on the class |
| C8 | torsion presentation: datum sits in the R_G contact term | conditional reading; its log-order treatment is unresolved |
| C9 | relevance to stationarity of S_D | unresolved (not claimed) |

## Proposed changes

**File: `chapters/appH-microscopic-proofs.tex`. Insert only; nothing is replaced or removed.**

- *Location.* Inside `\section{Problem B: replica Ward identity}`, immediately after the item-165 paragraph ("First-order \(\Sigma\)-data of the connection-sector insertion about radial nonconstant backgrounds", PRE L2500-2505). That paragraph supplies the setting, the path and both coefficients. The new paragraph goes immediately before the next paragraph.
- *Two-line anchor,* unique (1x in PRE at L2507; the heading alone also occurs 1x):
  `\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}` + CRLF + `The nearest published analogues compute entanglement of matrix degrees of freedom`
- *Previous boundary kept.* The anchor is preceded by the item-165 closer, verified byte-exact by the generator: "... and the insertion datum says nothing about stationarity of \(S_D\). Problem~B remains open and PROGRAMME CONDITIONAL." + CRLF CRLF.
- *Blank-line join.* The payload ends in CRLF CRLF.
- *Kept text.* All existing text is kept, including the Missing-step paragraph, the ledger status lines and Chapter 17.
- *Placement decision.* The dispatch suggested anchoring before the Missing-step paragraph (L1964). I placed the paragraph next to the item-165 paragraph it extends instead (see Decisions Taken).
- *Refs, cites, labels.* No `\ref`, no `\cite`, no `\label` added. Cross-references are textual ("the paragraph on the replica cone coefficient", "the paragraph on fermionic content", "the paragraph on fermion replica gluing", "the preceding paragraph"), following the B-section convention. Each target heading exists once: L2039, L2085, L2090, L2500.
- *Macros.* `\LUV` is not used. `\mathsf` and `\operatorname` are already used in appH.
- *Status sentence.* There is one closer, in the established B form: "Problem~B remains open and PROGRAMME CONDITIONAL." The B closer count goes from 10 to 11.
- *Stale passages.* None. The item-165 sentence "so the coefficient of the first-order datum is sector-dependent at a fixed background" remains true for the trace datum. The new paragraph explains it (fibre trace) without contradicting it, so no amendment is proposed.

```latex
\paragraph{Sector mixtures of the first-order \(\Sigma\)-data and the weight \(\kappa_X\) (conditional; not closure).}
Keep the setting, the block class and the path \(f_t=F(1+tQ)\), \(b_t=b(1-tQ)\) of the preceding paragraph, write \(\delta a=\partial_t\sqrt{G_\Sigma}|_{t=0}=-2Qb^2\), and for a density \(\mathcal E\) on \(\Sigma\) write \(\mathsf D[\mathcal E]=\partial_t[\sqrt{G_\Sigma}\,\mathcal E]|_{t=0}\).

\emph{Two channels.} For every bivector, \(\operatorname{tr}\mathcal B_\sigma=0\) and \(E=\nabla_\sigma\omega^\sigma+\omega_\sigma\omega^\sigma\) give
\[
  \operatorname{tr}E_v=4E_s+\operatorname{tr}(B_\sigma B^\sigma),\qquad
  \operatorname{tr}E_f=4E_s+\operatorname{tr}(\beta_\sigma\beta^\sigma),\qquad
  \operatorname{tr}(\beta_\sigma\beta^\sigma)=\tfrac12\operatorname{tr}(B_\sigma B^\sigma),
\]
with \(\beta_\sigma\) the spinor lift of the paragraph on fermionic content; the last identity follows from
\[
  \operatorname{tr}(\gamma^{\mu\nu}\gamma^{\alpha\beta})=-4\bigl(\delta^{\mu\alpha}\delta^{\nu\beta}-\delta^{\mu\beta}\delta^{\nu\alpha}\bigr).
\]
The three identities also hold where the path is not Poisson. With the weights of the paragraph on the replica cone coefficient and of the paragraph on fermionic content (scalars \(1\), connection sector \(1\), ghosts \(-2\) with the endomorphism \(E_s\), Dirac fields \(-1\)),
\[
  \sum_iw_i\operatorname{tr}E_i=N_wE_s+\kappa_X\operatorname{tr}(B_\sigma B^\sigma),\qquad
  N_w=\sum_iw_i\operatorname{tr}\mathbb I_i=N_s+2-4n_D,
\]
with \(\kappa_X=1-\tfrac12n_D\) the coefficient of \(\rho^2X\), since \(\operatorname{tr}(B_\sigma B^\sigma)=-X\) at Poisson bivectors.

\emph{First-order data.} Exact arithmetic over general two-jets of \(F\), \(Q\) and \(b\), with an independent finite-difference check on non-polynomial profiles, gives on \(\Sigma\)
\[
  \mathsf D[E_s]=-4F'(0)F(0)^{-3}\,\delta a,\qquad
  \mathsf D[\operatorname{tr}(B_\sigma B^\sigma)]=\mathsf D[X]=0 ,
\]
so that \(\mathsf D[\operatorname{tr}E_v]\) and \(\mathsf D[\operatorname{tr}E_f]\) both equal \(4\,\mathsf D[E_s]\). The coefficients \(-16F'(0)F(0)^{-3}\) and \(-4F'(0)F(0)^{-3}\) of the preceding paragraph therefore differ by the fibre trace \(4\): per fibre component the scalar, connection, ghost and Dirac sectors carry the same datum. The reason is a scaling. On \(\Sigma\) the path rescales \(b\) by the constant \(1-tQ(0)\), under which \(\sqrt{G_\Sigma}\,X\) is invariant, while the \((1,2)\)-derivatives of \(\Theta\) vanish at the centre of the radial profile; the datum comes from the factor \(f_t^{-2}\) of the \((1,2)\)-block of \(G^{-1}\) in \(\Box_G\ln\rho\). These data depend on \(Q\) only through \(Q(0)\). They therefore coincide with those of the path with constant \(Q\), along which \(f_t\) and \(b_t\) keep their separate variables and the bivector is Poisson for all \(t\).

\emph{Mixtures.} For real \(a\) and \(c\),
\[
  \mathsf D[a\operatorname{tr}E_v+cE_s]=-4(4a+c)F'(0)F(0)^{-3}\,\delta a ,
\]
so for \(F'(0)\neq0\) a combination cancels the first-order datum if and only if \(c=-4a\), that is, if and only if it is a multiple of \(\operatorname{tr}(B_\sigma B^\sigma)\), the channel weighted by \(\kappa_X\). The weight \(\kappa_X\) therefore enters the first-order datum of no combination, and for any combination the datum is fixed by its coefficient of \(E_s\). For the weighted sum above
\[
  \mathsf D\Bigl[\sum_iw_i\operatorname{tr}E_i\Bigr]=-4N_wF'(0)F(0)^{-3}\,\delta a .
\]
For \(n_D=0\) one has \(N_w=N_{\mathrm{tot}}=N_s+2\geq2\), and the weighted datum vanishes for no content. A combination with the weights of the replica functional cancels it only if \(N_w=0\); with a common proper-time limit this also removes the area term of the paragraph on the replica cone coefficient, which is proportional to \(\sum_iw_i\operatorname{tr}\mathbb I_i\). The value \(N_w=0\) occurs at \((N_s,n_D)=(6,2)\), where also \(\kappa_X=0\). The equality of the entropy and induced coefficients recorded in that paragraph holds for each sector separately, with vanishing contact terms, so it is linear in the weights and selects no other combination.

\emph{Curvature reading.} The same arithmetic gives
\[
  \mathsf D[R_G]=8b^2\bigl(F(0)Q'(0)+4F'(0)Q(0)\bigr)F(0)^{-3},
\]
so on the path with constant \(Q\) one has \(\mathsf D[E_s]=\tfrac14\mathsf D[R_G]\), and the first-order datum of the weighted sum is \(\tfrac14N_w\mathsf D[R_G]\), a quantity of the metric \(G\) alone. This is the Weitzenb\"ock identity quoted in the paragraph on the replica cone coefficient,
\[
  E_s=\tfrac14R_G+\tfrac1{16}T_{\lambda\mu\nu}T^{\lambda\mu\nu}+\tfrac18T_{\lambda\mu\nu}T^{\mu\lambda\nu},
\]
which holds on \(\Sigma\) at \(t=0\) and whose two torsion terms have vanishing first-order data, as \(X\) does. For \(Q'(0)\neq0\) the first-order datum of the difference of its two sides is \(-2b^2Q'(0)F(0)^{-2}\), the contribution of the direction that is not Poisson. With the coframe torsion as independent variable, where the scalar operator has \(Q_s=\tfrac14\), the smooth endomorphism \(E_s-\tfrac14R_G\) therefore has vanishing first-order datum on the path with constant \(Q\), and the datum sits in the curvature term that carries the contact term.

These statements are for the Poisson limit, the Gaussian order, one loop, \(\alpha=1\), the block class, first order in \(t\) on \(\Sigma\) along the path of the preceding paragraph, and the endomorphism part of the \(\Sigma\)-data; the statements about the replica weights are for \(n_D=0\), because for Dirac fields the coefficient with which \(\operatorname{tr}E_f\) enters depends on the gluing of the paragraph on fermion replica gluing. They do not treat the other terms of the logarithmic coefficient (curvature of \(\Sigma\), bundle curvature, edge and holonomy terms), the treatment of the conical delta of \(R_G\) at the logarithmic order, mixed-component directions, second order in \(t\), the Lorentzian section or the emergent metric; they do not decide which combinations other than those of the replica functional are admissible, and they say nothing about stationarity of \(S_D\). Problem~B remains open and PROGRAMME CONDITIONAL.
```

## Verification scripts

All scripts live in `proposals/207-b-nonblock-h2-kx-sector-mixture/`.

- **`jet207.py` (sha1 cbf3213a), `geom207.py` (7055357), `ext207.py` (a1c0b4fb).** Exact jet arithmetic over Q(F0,F1,q0,q1,b0,b3,b4,b33,b34,b44). The ring is QQ[x1..x4,t], truncated at x-degree 2 and t-degree 1. Each derivative costs one degree of accuracy; densities use at most two nested derivatives, so values at the origin are exact. The modules implement:
  - jets of F(r^2), Q(r^2) and a general b(x3,x4);
  - Theta, omega, G, rho, E_s, B^sigma, tr BB, X;
  - tr E_v directly from E = nabla w + w w;
  - the spinor trace via explicit Euclidean gammas;
  - the Ricci scalar of a diagonal metric;
  - Weitzenboeck torsion invariants;
  - the Schouten bracket.
- **`verify207_r1.py` (a953dd8a): PASS=30, 15 controls fired, 0 dead.**
  - V0: jet inverse; gamma trace table.
  - V1: delta a, rho first-order exactness, D[E_s], D[tr BB] = D[X] = 0, the fibre identity at t = 0, tr B = 0, the direct tr E_v decomposition at t^0 and t^1, D[tr E_v] = 4 D[E_s], the spinor-lift identity at t^0 and t^1, no Q'(0) dependence.
  - V2: mixture formula and solve (c = -4a); weighted datum -4 N_w...; n_D = 0 identity at N_s in {0,1,6,13}; kappa_X drop-out; the (6,2) value; nonzero for N_s = 0..39.
  - V3: D[R_G], the constant-Q equality, the Weitzenboeck identity and first-order residue, torsion silence, the Ricci routine validation.
  - V4: Schouten zero iff Q'(0) = 0.
  - V5: off-class teeth. A non-radial F or a Q depending on x3 make D[X] nonzero.
- **`fd207_r1.py` (817943d7): FD207 PASS, worst 4.0e-28.** An independent mpmath finite-difference computation with no jets and no truncation, on two non-polynomial profile sets at off-default points of Sigma:
  - case A: F = 1.3e^{0.4u} + 0.1u^2, Q'(0) = 0.3, b with a sin term, point (0, 0, 0.3, -0.2);
  - case B: F = 0.8/(1+0.9u), so F' < 0; Q(0) = -2.5, Q'(0) = 0; b with a cos term, point (0, 0, -0.7, 0.4).
  - It checks D[E_s], D[X], D[tr BB] and D[R_G] against the closed forms, and D[E_s] = D[R_G]/4 in case B.
  - Controls: coefficient 8 -> 9 rejected in both cases; an off-class path gives D[X] = -0.1418, which matches the jet formula -4b3/(5b0).
- **`make207_r1.py` (e33aec92): MAKE207 PASS.** The kit generator:
  - kit selftest PASS (23 controls);
  - PRE pin, anchor uniqueness and adjacency to the item-165 closer, inside sec:status-B;
  - CRLF re-derivation, escape survival plus control;
  - kit guards CLEAN, all CTRL-FIRED;
  - 16 content pins with removal controls; overclaim, cite and label guards with two controls;
  - canonical splice; writes `appH-spliced-r1.tex` and `splice-r1.txt`.
- **`cert207_r1.py` (d654bce1)** compiles out of repo:
  - `pre`: baseline, 543 pages, 0 overfull, 0 undefined;
  - `post`: 545 pages, 0 overfull > 2pt (max 0.000pt), 0 undefined citations or references, 0 multiply defined, git diff --check clean with a firing control, new-text probes present, closer count 11 in PDF text and in source, negative probes 0 with controls.
- **`test_pins_r1.py` (a8125daa): TESTPINS207 PASS.** A kit-independent slice recomputation of POST, with hashes of all artifacts.

### Reproduction pack (run from the repository root)

```
python -B proposals/207-b-nonblock-h2-kx-sector-mixture/verify207_r1.py   # -> CONTROLS fired=15 dead=0 ; VERIFY207 PASS (PASS=30 FAIL=0)
python -B proposals/207-b-nonblock-h2-kx-sector-mixture/fd207_r1.py       # -> FD207 PASS worst ~4e-28
python -B proposals/207-b-nonblock-h2-kx-sector-mixture/make207_r1.py     # -> payload guards: CLEAN ; MAKE207 PASS
python -B proposals/207-b-nonblock-h2-kx-sector-mixture/cert207_r1.py post   # -> 545 pages, Overfull >2pt 0, CERT207 post PASS (<=10 min)
python -B proposals/207-b-nonblock-h2-kx-sector-mixture/cert207_r1.py pre    # -> 543 pages baseline, CERT207 pre PASS
python -B proposals/207-b-nonblock-h2-kx-sector-mixture/test_pins_r1.py  # -> TESTPINS207 PASS (fails=0)
```

Expected invariants (verify207 SUMMARY):
- D[E_s] = 8 F1 b0^2 q0/F0^3;
- D[trE_v] = 32 F1 b0^2 q0/F0^3;
- D[trBB] = D[X] = 0;
- D[R_G] = 8 b0^2 (F0 q1 + 4 F1 q0)/F0^3;
- Weitzenboeck residue = -2 b0^2 q1/F0^2;
- weighted = 8 F1 b0^2 q0 (N_s - 4n_D + 2)/F0^3.

Kit lines:
- `SELFTEST PASS (23 positive controls fired; ...)`; `payload guards: CLEAN`; CTRL-FIRED for closer-count, closure-claim, process-language, new-label, escape-tail, inline-split, double-backslash-cmd, orphan-name (full list in make207_r1-output.txt).
- `PRE sha1 4ece007146c23cf94897b305ad01dff865b43d6b 1232462 B` (CRLF = 6268, bare LF 0).
- `INS sha1 993c298bc02de766c5ce90f7d89973e3a2df16d1 6218 B CRLF=49` (source 6,168 B, sha1 52ecff19..., pure LF).
- `POST sha1 b3644a02936281f291a0c3fc5f34def93d48c5f8 1238680 B`. Anchor at PRE line 2507 and POST line 2556; payload at POST lines 2507-2555.
- `CERT PASS` (post): 545 pages; Overfull hbox total 0, > 2.0pt 0.

Note: cert probe "vanishes for no content" counts 2 in the PDF because the phrase already occurs once elsewhere. In the payload it is pinned exactly once.

## Decisions Taken

- **D1. Route (a), not (b).** The admissibility question is answered from recorded structure: the replica weights of ln Z_n (L2047) and the operator forms (L4656-4668, L2085). It is not answered by importing the Susskind-Uglum criterion as a hypothesis.
  - *Reason.* The mixture theorem (C4) shows that admissibility enters only through the E_s coefficient. The manuscript fixes that coefficient for the replica functional (N_w).
  - *Rejected.* Importing SU as an assumption (it would be a supplied input). That is also unnecessary: SU is already recorded at Lambda^2 in these variables and is linear in the weights (C6).
- **D2. Anchor next to the item-165 paragraph,** before the "Nearest published statements" heading, not before the Missing-step paragraph.
  - *Reason.* The paragraph extends the item-165 data and keeps its setting ("Keep the setting ... of the preceding paragraph"). Placing it at L1964 would break that reference and separate it from its data.
  - The anchor is unique; the two-line form is used for safety.
- **D3. Dirac scope.** The trace identities (C1, C2) are stated for every n_D. The replica-weight consequence (C5) is restricted to n_D = 0, because the coefficient of tr E_f at this order depends on the gluing (L2085 records two inequivalent gluings).
  - *Rejected.* Asserting the Dirac weighted datum under the unrotated gluing, since that gluing is not selected.
- **D4. Curvature reading bundled.** It is included because it uses the same jets and the same path, and it turns the edge's negative half into a positive datum: D[E_s] = D[R_G]/4 on the Poisson members, which identifies where the datum sits.
  - *Rejected.* A separate package; it would duplicate the whole setting.
- **D5. No amendment of the item-165 text.** Its "sector-dependent at a fixed background" sentence is correct for trace data. The insert explains it without contradicting it.
- **D6. Hazard handling.** Rather than restricting to Q' = 0, I proved the endomorphism data depend only on Q(0). Only the R_G datum and the Weitzenboeck residue carry Q'(0); both are stated with that qualification.

## Milestone assessment

Routine. No critical-path step is derived. The package supplies a reduction lemma (any mixture's first-order Sigma datum is fixed by its E_s coefficient; kappa_X drops out) and a positive conditional datum ((N_w/4) D[sqrt(G_Sigma) R_G] on the Poisson members). Neither closes or labels anything.

## Status-label recommendation

- The current critical-path set (ch17 L660-668; ledger) is A, B, C, D1, E, F, G-derived and N.
- Affected label: B only. Recommendation: unchanged (OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL).

## Author decision needed

None.

## Remaining open step

To close B, the original target still needs all of the following:
- delta S_D = 0 for fixed-volume tensor-block variations, derived from the matrix action;
- the full Sigma-local entropy functional, not only its endomorphism part;
- the delta<H> side of the first law;
- the map from G (the Theta-built metric) to the emergent metric, without ass:dictionary.

Ranked avenues, derivation-first:
1. **Log-order Sigma functional on the Poisson members.** Compute the first variation along the constant-Q path of the complete logarithmic Sigma coefficient for the weighted content: Sigma curvature, R_aa, R_abab and extrinsic terms, plus the log-order treatment of the conical delta of R_G in the torsion presentation (Q_s = 1/4).
   - *Aim (positive).* Show the whole Sigma-local first-order entropy response is N_w times a functional of G alone (a Wald / Jacobson-Myers-type entropy of G). That is derivation-grade input for "the area contribution and its relation to the metric".
   - *Transfers from here:* C2, C3 and C7.
2. **Directions where the kappa_X channel is live.** Mixed-component, non-radial or Q(x3)-dependent directions (frontier `B.nonblock-h2-mixed-firstvar`). The V5 teeth show D[X] != 0 there. This is the only place a kappa_X-weighted Sigma term can enter a first-order datum, and hence where the comparators' required 2 kappa_X index weight (L2483-2485) could be supplied.
   - *Transfers from here:* the decoupling C4.
3. **Dirac replica weights at log order** under each recorded gluing (twisted-cone relative-order-s coefficient).
   - *Decides* whether the N_w factorisation (C5) holds with fermions, including the (6,2) content where N_w = kappa_X = 0.
   - *Gating.* The gluing choice itself is gated upstream on Problem A / ass:EE (L2085 scope sentence). The computation per gluing is not gated.
4. **`B.nonblock-h2-kx-family-stationarity`.** With C4, the kappa_X completion problem can treat the first-order datum as fixed: (N_w/4) D[R_G] on the Poisson members.
5. *(Bottom; negative-only.)* Re-scanning other n_D = 0 contents or other real mixtures for cancellation. This is settled by C4 and C5 and should not be dispatched.

## Special instructions for the gatekeeper

- **Do not assert.**
  - Any stationarity of S_D.
  - That the datum is the complete Sigma-local response.
  - That G is the emergent metric.
  - Any Dirac replica-weight statement (payload scope: n_D = 0).
  - That the SU criterion was imported or used as a premise.
- **Re-derive.**
  - The scaling argument for D[X] = 0.
  - The by-hand D[E_s] (the (1,2) Laplacian of ln F at the centre is 4F'(0)/F(0)).
  - The spinor identity tr beta beta = (1/2) tr BB from the gamma trace.
  - The weighted sum with the ghost endomorphism E_s (L4653, L4668).
- **Off-default values.** fd207 case B has negative F', negative Q(0) and an off-centre point.
  - Try a profile with F'(0) = 0: the datum must vanish, consistent with item 165.
  - Try Q'(0) != 0 in the R_G check: the residue appears.
- **Conventions.** The Weitzenboeck check uses T_{lmn} with the upper index lowered and TT' = T_{lmn} T^{mln}. The identity holds at t = 0 in this convention, which validates it against L2055. N_134 sign: unaffected, since the E data are Q'(0)-free.
- **Notation.** `N_w` is new notation, defined inside the paragraph. It equals N_tot at n_D = 0 and does not redefine N_tot.
