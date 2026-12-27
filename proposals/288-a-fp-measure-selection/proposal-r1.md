# Proposal 288-a-fp-measure-selection, round 1

## Result

The Faddeev-Popov (FP) structure of the Gaussian integral about X does not select the Darboux tuple Y or the weights h. It does show that the selection of item 196 is a gauge-fixing of that integral, not an additional input of a new kind. Four statements:

- **(i) Exact, any signature for the algebra.**
  - The FP operator of the background gauge about Y at X is M_{Y,X} = h ad_Y ad_X.
  - Its antisymmetric part is ad_c with c = h[Y,X].
  - For Darboux Y with X−Y Hilbert-Schmidt (HS), M_{Y,X} is symmetric iff Y is critical for S_h.
  - d²S_h/dt² along e^{itg} equals 2Tr(g M_{Y,X} g) for every Y. So at a critical point the FP operator is half the Hessian of S_h on the orbit, and the S_h critical points are exactly the Gribov copies of that gauge.
  - The S_h minimiser is the copy of smallest S_h, i.e. the minimal background gauge with weights h.
  - Lorentzian: the symbol of −Δ_K is indefinite.
- **(ii) Exact (finite-dimensional FP identity, applied formally).**
  - On shell, Γ_1[Y;X] and gauge-invariant expectations do not depend on Y, h or ξ.
  - In class (ii) at first order on the Euclidean section, X is on shell only if F = 0. So the Gaussian integral about a nontrivial X is off shell, which is the loophole the brief asked about.
- **(iii) Nielsen identity, exact in finite dimensions; second order in ε.**
  - Off shell, dΓ_1/dt = −Tr(P⁻¹ B_X M⁻¹ Ġ_h), with B_X linear in the equation of motion.
  - Hence Γ_1 along the orbit is Γ_1[x;X] + ε²ℓ_A(G) + O(ε³), with ℓ_A linear in G. So Γ_1 has no isolated critical point at the order at which S_h selects.
  - For h = √ξ w, ℓ_A ≡ 0 by an exact trace identity (central commutators plus Noether). It also holds with any regulator that is a function of L.
- **(iv) Weyl calculus, leading order in a cutoff on the ghost operator's own spectrum.**
  - The ghost factor alone, −ln det M_{Y,X}, contains +cΛ²S_h[Y;X] with c > 0.
  - So its stationarity returns the S_h selection with the gauge-function weights h. This is circular, because h is whatever was put into the gauge function.
  - A cutoff on a different symbol gives a tensor that is in general not ∝ h.

**Bounded no-go.** No selection of Y or h comes from the measure within this class:
- gauge-invariant data, at any order (formal FP);
- Γ_1 at one loop and O(ε²) (Euclidean, C=0, class (ii));
- the ghost factor at leading order in Λ, with its own-spectrum cutoff.

**Positive datum.**
- Identification: S_h-critical ⟺ FP operator symmetric ⟺ X on the background slice about Y. At a critical point, FP operator = ½ Hessian.
- The constancy of Γ_1 at O(ε²) in the Feynman-type gauge h = √ξ w. This is the gauge that 286 (i) singles out by the Laplacian criterion.

## Target and status
- Problem A, matrix-to-modular map (appH `sec:status-A`). Ledger, verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- Original target: derive Assumption~\ref{ass:dictionary} (ch17), via the error-controlled identification in A's Missing step.
- Sub-target: the selection of the Darboux tuple, and of its weight h, in the Jordan-cut construction. Upstream items: 196, 198, 200.
- Dependencies: the eq:Smatrix second variation (L1325-1336), the Darboux-tuple paragraph (ii) and the weights paragraphs.
- Classification: PROGRAMME-CONDITIONAL sub-lemma plus a bounded no-go. A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.
- No discrepancy between the ledger and ch17 for A. One ledger-file oddity: a header "## 209 - A.map.rank4-affinity-injective" (dated 2026-12-13) sits before "## 200". It looks like a different numbering scheme. The last pipeline ordinal is 201, so 202 is correct.

## Source reading
Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT. appH is pinned at sha1 8144b31b… / 1615154 B. I read in full:
- appH L2190-2353: the Darboux, weights and weights-from-action paragraphs, and A's Missing step;
- appH L1322-1336: S_2, the background gauge term and the ghost operator;
- appH L3645-3662, the ghost-determinant covariance passage;
- ch03 eq:Smatrix;
- review 286-r2 (ranked avenues; classes (iii) and (iv) of 286 are not re-attempted);
- review 284-r2 (bounded classes);
- reports/sme-scout-20261226-1600.md, A-1 to A-4.

`label_index.py eq:Smatrix` gives the definition at ch03:143. The use sites are the appH fluctuation paragraphs; I read the one at L1325. This is not a full scan; the 3(a) scan for ordinal 202 is the gatekeeper's.

## Research and reasoning
Setting: eq:Smatrix with C=0 and no matter. Pairing Σ_k Tr(a_k b_k) on the Euclidean section. T_X u = i[X,u] and G_h(a) = h[Y,a].

**(i) Symmetry.**
- For finite-rank self-adjoint u, v: Tr(v M u) − Tr(u M v) = −h Tr([[Y,X],v]u)·(−1) = Tr(v[c,u]), using the Jacobi identity [ad_A, ad_B] = ad_{[A,B]}. The sign was checked numerically (P1a).
- c = h[Y,X−Y] because h is symmetric.
- If c commutes with all finite-rank operators, c = λ·1. In the Weyl calculus of Darboux Y, ad_{Y^μ} acts on symbols exactly as iθ^{μα}∂_α. So ĉ(k) = (function of k) × (L² function), and it cannot equal λδ(k) unless λ = 0.
- Symmetric ⟺ c = 0 ⟺ the critical condition of the Darboux paragraph.

**(i) Hessian.**
- S_h(t) = S_h(0) + 2h Tr((Y_t−Y)b) + h Tr((Y_t−Y)(Y_t−Y)), with b = Y−X.
- The t² coefficient is −h Tr([g,[g,Y]]b) − h Tr([g,Y][g,Y]).
- Jacobi gives −h Tr(g[[g,Y],b]) = −Tr(g[g,c]) − Tr(g h ad_Y ad_b g), and the first of these is identically 0.
- Total: Tr(g h ad_Y ad_Y g) − Tr(g h ad_Y ad_{Y−X} g) = Tr(g M_{Y,X} g). This holds for every Y (P1b, including indefinite h).
- At a critical point, Hessian = 2M (P1c, finite-difference Hessian vs 2M, rel. 4e-6).
- Covariance: S_h[UYU*;X] = S_h[Y;U*XU]. So the critical points on the orbit are the copies of X on the background slice about Y (Gribov copies), each with FP factor det(½Hess).
- The slice {a : h[Y,a] = 0} is h-orthogonal to the orbit tangent i[g,Y], because h Tr(i[g,Y^μ]a^ν) = −i Tr(g h[Y^μ,a^ν]). So the brief's "orthogonal slice" candidate is the same criticality condition, and "the metric the action induces" is h = w, which is 286's input (ii).

**(ii) On shell.**
- If 𝖣_X T_X = 0, then in finite dimensions decompose V = (range T)^⊥ ⊕ range T. The Schur complement of the gauge block vanishes.
- This gives det(𝖣+ξ⁻¹G*G) = det'𝖣 · det(G T)² / (ξ^m det T*T). So Γ_1 = ½ ln det'𝖣 − ½ ln det T*T + const(ξ), independent of G (P2: spread 7e-11 over 27 cases of Y, h, ξ).
- First-order EOM: E_k = Σ_l w_l[X_l,[X_l,X_k]] with X = x + θ_0A. Since ad_{x^l} = iθ^{lγ}∂_γ on symbols, E_k = −K_w^{γα}θ^{kβ}∂_γF_{αβ}.
- Euclidean K_w > 0: in Fourier, (Kq)^αF̂_{αβ} = 0 with F̂ = q∧Â forces Â ∥ q, so F = 0 (P4, exact rank 3).
- Lorentzian (teeth): on the cone q·Kq = 0 the kernel contains Â with F̂ ≠ 0 (P4).

**(iii) Nielsen identity.** Let P = 𝖣 + G*G/ξ and M = G T_X. Then:
- PT = B + G*M/ξ, so P⁻¹G*/ξ = (T − P⁻¹B)M⁻¹;
- d(½ ln det P) = Tr(P⁻¹G*Ġ)/ξ = Tr(M⁻¹ĠT) − Tr(P⁻¹BM⁻¹Ġ);
- so dΓ_1 = −Tr(P⁻¹BM⁻¹Ġ).

Checks:
- P2: finite difference against the formula, agreement 1e-8.
- B = 𝖣_X T_X = (i[E_k,·])_k: P2 gives err 3e-15 with the sign +.
- Order counting: B = O(ε) and Ġ = O(ε) per unit G. So dΓ/ds = ε²ℓ + O(ε³), and Γ is affine in G at O(ε²).
- Toy model, Myers fuzzy sphere (D = 3, N = 3, x = J stationary, ker 𝖣 = gauge directions only):
  - the s² coefficient of Γ_1 scales as ε³ or higher (ratio per halving ≥ 7, observed 8.4 to 19);
  - the s² coefficient of S_h scales as ε² (ratio 4.00);
  - the s² coefficient of the ghost factor alone scales as ε² (ratio 4.00).

**(iii) Feynman-type cancellation (Darboux, Euclidean, h = √ξ δ).** Here P_0 = L⊗1 (286 (i); central commutators kill the third term of 𝖣), M_0 = √ξ L, and Ġ = √ξ ad_{iε[G,x_k]} per component. Then:
- ℓ ∝ Σ_k Tr(L⁻¹ad_{E_k}L⁻¹ad_{[G,x_k]});
- write ad_{[G,x_k]} = [ad_G, ad_k];
- ad_k commutes with L, so by cyclicity ℓ ∝ Tr(L⁻¹ad_{Σ[x_k,E_k]}L⁻¹ad_G);
- this is 0 by the linearised Noether identity Σ_k[x_k,E_k^{(1)}] = 0, which follows from Σ_k[X_k,E_k] ≡ 0 and E(x) = 0.

The argument is unchanged with L⁻¹ replaced by any f(L), e.g. a regularised inverse. P3 checks it:
- exact identity, N = 3 and 5, with commuting x and R = (L+1)⁻¹: 1e-15;
- Noether: 1e-15;
- teeth: random E gives a nonzero result, and noncommuting x breaks the identity (diff 0.09).

Proposal-only observations, not in the payload:
- (a) In the toy, h ∝ δ gives ℓ = O(ε³) for every ξ tested (1, 0.3, and 2δ with ξ = 4). Random h and diag(1,2,3) give ℓ/ε² → −0.41 and 0.16, nonzero. Note that the fuzzy-sphere Casimir also commutes with ad_x, so this toy is a symmetric background and cannot decide the generic case.
- (b) For Darboux, Euclidean, h = λδ and any ξ, the extra longitudinal part (ξ−1)D_kD_jL⁻² of P_0⁻¹ gives an integrand ∝ Σ_jÊ_j(q)(θp)_j (θp)·(θq) sin²(p∧q/2)/(|θp|⁴|θ(p+q)|²). In v = θp, the reflection in the hyperplane ⊥ q fixes θq (q·θq = 0) and every scalar factor, and flips v·q. So the v-integral is ∝ (θq)_j and vanishes by Noether. This suggests constancy for every ξ when h ∝ w, under regulators that are functions of L at the two momenta. It is not put in the payload because it is a Weyl-calculus argument that I have checked only through the toy.

**(iv) Ghost factor alone.**
- M_{x,x+f} = M_0 + h ad_x ad_f exactly. The first-order trace vanishes because ⟨k|ad_f|k⟩ ∝ sin 0.
- Second order: −½Tr((M_0⁻¹h ad_x ad_f)²) = −½∫d⁴q f̂^ν(q)f̂^λ(−q) ∫d⁴p (hθp)_ν(hθ(p+q))_λ 4sin²(p∧q/2)/(pKp·(p+q)K(p+q)), up to Fourier normalisation.
- Planar part 2(·): leading Λ² tensor ∫_{pKp≤Λ²}(hθp)(hθp)^T/(pKp)² = (π²Λ²/4)h/(|det θ|√det h).
  - Substitute v = θp and z = h^{1/2}v; then use ∫_{|z|≤Λ}zz^T|z|⁻⁴ = (π²Λ²/4)I.
  - P5: exact sympy angular identity; Monte Carlo over S³ with 2e6 samples gives rel 1e-3 for 3 random h.
  - Teeth: a cutoff on another symbol is not ∝ h (deviation ≥ 5e-2).
- The nonplanar part −2cos(p∧q) is o(Λ²) for fixed f by Riemann-Lebesgue. The q-dependence of the planar part is O(log Λ).
- So −ln det M_{Y,X} ⊃ +cΛ²h Tr(ff) = cΛ²S_h[Y;X] (covariance: f = X'−x and S_h[Y;X] = S_h[x;X']), at second order in f, with c > 0.
- Toy: the ghost factor's s² coefficient is O(ε²) and is cancelled in Γ_1 (P2).

**Literature.**
- I used no external result beyond standard FP/Nielsen/Gribov concepts, all derived in-text. There is no citation, so no bib.
- SME A-1's leads were not imported: the IIB Gribov abstract arXiv:2608.09598 and arXiv:2501.17798 are not independently verified and not cited.

**Comparison with the original target.** The target needs a derived matrix-to-modular map. This package settles where the tuple selection does not come from, namely the measure. It identifies the selection as a gauge-fixing with a symmetric FP operator. The choice of h stays an input, as 200 recorded.

## Claim classification
| Claim | Class |
|---|---|
| M_{Y,X} − M_{Y,X}^T = ad_c, c = h[Y,X−Y] | established identity (exact, any signature) |
| symmetric ⟺ S_h-critical (Darboux Y, X−Y HS) | established (exact, Weyl-calculus Fourier argument) |
| d²S_h/dt² = 2Tr(gMg) for all Y; Hessian = 2M at critical points; critical points = Gribov copies | established identity |
| minimiser = smallest-S_h copy (minimal background gauge with weights h) | established reformulation; the prescription is an input |
| −Δ_K positive (Euclidean), indefinite symbol (h = η) | established |
| on-shell Y,h,ξ-independence of Γ_1 and gauge-invariant expectations | established in finite dimensions; formal for HS fluctuations |
| first-order on-shell ⟺ F = 0 (Euclidean, class (ii)) | established (first order) |
| Nielsen identity; B_X = 𝖣_X T_X = (i g²[E_k,·])_k | established in finite dimensions; formal for HS |
| Γ_1 affine in G at O(ε²), no isolated critical point | conditional on formal traces; second order in ε |
| ℓ_A ≡ 0 for h = √ξ w (Euclidean Darboux), any regulator f(L) | established trace identity (formal trace, cyclicity) |
| ghost factor ⊃ +cΛ²S_h with own-spectrum cutoff | conditional (regulator, leading order in Λ, second order in f) |
| constancy for h ∝ w at ξ ≠ √… (proposal only) | conjecture with toy evidence; not in payload |
| measure fixes h or Y | unresolved, with a bounded negative for the stated classes |

## Proposed changes
**File:** `chapters/appH-microscopic-proofs.tex`.

**Placement.** Insert one paragraph directly before the unique anchor `\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated`, that is, after the item-200 paragraph. That paragraph's closer is "...decide whether replica traces or entropies of the cut depend on \(h\), and close nothing in Problem~A." and it directly precedes the anchor; the generator asserts this.

Nothing is replaced. All existing text is kept. There are no new labels, no citations and no bib changes. The only `\ref` is `\eqref{eq:Smatrix}`, which exists at ch03:143.

```latex
\paragraph{The Faddeev--Popov structure of the Darboux-tuple selection (derivation within the class; not closure).}
Keep the notation of the three preceding paragraphs, with Equation~\eqref{eq:Smatrix} at \(C_{\mu\nu\lambda}=0\) and no matter term.
For a tuple \(Y\) and coordinate matrices \(X\), take the Gaussian integral over the fluctuations \(\mathsf a\) about \(X\) with the gauge function \(G_h(\mathsf a)=h_{\mu\nu}[Y^\mu,\mathsf a^\nu]\) about \(Y\), the gauge term of the preceding paragraph and the linearised gauge transformations \(\mathsf a=T_X\mathsf u\), \((T_X\mathsf u)^\nu=\mathrm i[X^\nu,\mathsf u]\).
Its Faddeev--Popov operator and one-loop effective action are
\[
  M_{Y,X}\mathsf u=h_{\mu\nu}\,[Y^\mu,[X^\nu,\mathsf u]],\qquad
  \Gamma_1[Y;X]=\tfrac12\ln\det\bigl(\mathsf D_X+\xi^{-1}G_h^{*}G_h\bigr)-\ln\det M_{Y,X},
\]
with \(\mathsf D_X\) the operator of \(S_2\) about \(X\), up to a constant that depends on \(\xi\) only.

(i) \emph{Symmetry and Hessian.} For self-adjoint \(\mathsf u,\mathsf v\) of finite rank the Jacobi identity gives
\[
  \operatorname{Tr}(\mathsf v\,M_{Y,X}\mathsf u)-\operatorname{Tr}(\mathsf u\,M_{Y,X}\mathsf v)=\operatorname{Tr}(\mathsf v\,[c,\mathsf u]),\qquad
  c=h_{\mu\nu}[Y^\mu,X^\nu]=h_{\mu\nu}[Y^\mu,X^\nu-Y^\nu],
\]
so \(M_{Y,X}\) is symmetric for the trace pairing if and only if \(c\) commutes with every operator of finite rank.
For a Darboux tuple \(Y\) with \(X-Y\) Hilbert--Schmidt the symbol of \(c\) in the Weyl calculus of \(Y\) is \(\mathrm ih_{\mu\nu}\theta_0^{\mu\alpha}\partial_\alpha\) applied to square-integrable symbols, whose Fourier transform is a function, so \(c\) is a multiple of the identity only if \(c=0\).
Hence \(M_{Y,X}\) is symmetric if and only if \(Y\) is a critical point of \(S_h\), that is, if and only if \(X\) lies on the slice of the background gauge about \(Y\), which is the orthogonal complement for the form \(h\) of the tangent directions \(\mathrm i[\mathsf g,Y]\) of the orbit.
Along \(t\mapsto e^{\mathrm it\mathsf g}Ye^{-\mathrm it\mathsf g}\), for self-adjoint \(\mathsf g\) of finite rank and every \(Y\),
\[
  \frac{\mathrm d^2}{\mathrm dt^2}\,S_h\Big|_{t=0}=2\operatorname{Tr}(\mathsf g\,M_{Y,X}\mathsf g),
\]
the term \(\operatorname{Tr}(\mathsf g[\mathsf g,c])\) being zero, so at a critical point the Faddeev--Popov operator is half the Hessian of \(S_h\) on the orbit.
Since \(S_h[e^{\mathrm iG}Ye^{-\mathrm iG};X]=S_h[Y;e^{-\mathrm iG}Xe^{\mathrm iG}]\), the critical points on the orbit are the gauge copies of \(X\) on that slice, each with Faddeev--Popov determinant the determinant of half the Hessian there, and the minimiser of (ii) of the Darboux-tuple paragraph is the copy of smallest \(S_h\), the one retained when this gauge is fixed by minimising \(S_h\) on each orbit.
At \(Y=X=x\) the operator is \(-\Delta_K\), positive on the Euclidean section; for \(h=\eta\) its symbol \(k_\alpha K^{\alpha\beta}k_\beta\) is indefinite.

(ii) \emph{Gauge-invariant data.} If \(X\) is stationary, \(\mathsf D_X\) annihilates the range of \(T_X\), and the finite-dimensional Faddeev--Popov identity gives, for every \(Y\), \(h\) and \(\xi>0\) with \(M_{Y,X}\) invertible,
\[
  \Gamma_1[Y;X]=\tfrac12\ln\det{}'\mathsf D_X-\tfrac12\ln\det\bigl(T_X^{*}T_X\bigr),
\]
with \(\det'\) on the orthogonal complement of the range of \(T_X\), independent of \(Y\) and \(h\); so are the expectation values of gauge-invariant functions.
In the class of (ii) of the Darboux-tuple paragraph, at first order, the equation of motion reads \(K_w^{\gamma\alpha}\partial_\gamma F_{\alpha\beta}=0\) with \(K_w=\theta_0^{\mathrm T}w\,\theta_0\); on the Euclidean section \(K_w\) is positive definite and, with \(\mathrm dF=0\), the only square-integrable solution is \(F=0\), where \(Y=X\) at this order.
For \(F\neq0\) the Gaussian integral about \(X\) is therefore taken off shell, and the identity does not apply to it.

(iii) \emph{One loop off shell.} On the Euclidean section let \(\mathsf P=\mathsf D_X+\xi^{-1}G_h^{*}G_h\) and \(B_X=\mathsf D_XT_X\), which by gauge invariance of the action is \(\mathsf u\mapsto(\mathrm ig_{\mathrm{YM}}^2[E_k,\mathsf u])_k\), with \(E_k\) the derivative of the action with respect to \(X^k\).
For a family \(Y_t\), with \(\dot G_h\) the derivative of the gauge function, the finite-dimensional identity
\[
  \frac{\mathrm d}{\mathrm dt}\Gamma_1[Y_t;X]=-\operatorname{Tr}\bigl(\mathsf P^{-1}B_X\,M_{Y_t,X}^{-1}\dot G_h\bigr)
\]
holds, and it vanishes on shell.
For \(Y=e^{\mathrm i\epsilon G}xe^{-\mathrm i\epsilon G}\) and \(X=x+\epsilon\,\theta_0A\) both \(B_X\) and \(\dot G_h\) are of order \(\epsilon\), so
\[
  \Gamma_1[e^{\mathrm i\epsilon G}xe^{-\mathrm i\epsilon G};X]=\Gamma_1[x;X]+\epsilon^2\ell_A(G)+O(\epsilon^3)
\]
with \(\ell_A\) linear in \(G\): at the order at which \(S_h\) is the positive quadratic form of the Darboux-tuple paragraph, \(\Gamma_1\) is affine in \(G\) and has no isolated critical point.
For \(h=\sqrt\xi\,w\) one has \(\mathsf P=L\otimes1\) and \(M_{x,x}=\sqrt\xi\,L\) at \(x\), with \(L=\sum_lw_l\,\mathrm{ad}_l^2\), and, with \(E_k\) at first order, \(\ell_A(G)\) is a multiple of
\[
  \sum_k\operatorname{Tr}\bigl(L^{-1}\mathrm{ad}_{E_k}L^{-1}\mathrm{ad}_{[G,x_k]}\bigr)
  =\operatorname{Tr}\bigl(L^{-1}\mathrm{ad}_{\sum_k[x_k,E_k]}L^{-1}\mathrm{ad}_G\bigr)=0,
\]
because the \(\mathrm{ad}_k\) commute with each other and with \(L\) and \(\sum_kw_k[X_k,E_k]=0\) holds identically; the same holds with \(L^{-1}\) replaced by any function of \(L\), so for this gauge \(\Gamma_1\) is constant on the orbit at order \(\epsilon^2\).

(iv) \emph{The ghost factor alone.} By covariance \(\ln\det M_{Y,X}=\ln\det M_{x,X'}\) with \(X'=e^{-\mathrm i\epsilon G}Xe^{\mathrm i\epsilon G}=x+f\), and \(M_{x,X'}=M_{x,x}+h_{\mu\nu}\mathrm{ad}_{x^\mu}\mathrm{ad}_{f^\nu}\) exactly.
In the Weyl calculus of \(x\) the diagonal of \(\mathrm{ad}_f\) vanishes, so the term of first order in \(f\) is zero and the term of second order is
\[
  -\tfrac12\operatorname{Tr}\bigl((M_{x,x}^{-1}h_{\mu\nu}\mathrm{ad}_{x^\mu}\mathrm{ad}_{f^\nu})^2\bigr).
\]
With the cutoff \(k_\alpha K^{\alpha\beta}k_\beta\le\Lambda^2\) on the spectrum of \(M_{x,x}=-\Delta_K\),
\[
  \int_{k\cdot Kk\le\Lambda^2}\frac{(h\theta_0k)(h\theta_0k)^{\mathrm T}}{(k\cdot Kk)^2}\,\mathrm d^4k
  =\frac{\pi^2\Lambda^2}{4\,|\det\theta_0|\sqrt{\det h}}\;h ,
\]
and the nonplanar part is of lower order by the Riemann--Lebesgue lemma, so for rapidly decreasing \(f\) the part of order \(\Lambda^2\) of the term of second order in \(f\) of \(-\ln\det M_{Y,X}\) is \(c\,\Lambda^2S_h[Y;X]\) with \(c>0\).
Stationarity of the ghost factor on the orbit thus returns, at leading order in \(\Lambda\), the selection by \(S_h\) with the weights of the gauge function, while a cutoff on \(k\cdot K'k\) with \(K'\) not a multiple of \(K\) gives a tensor that is in general not a multiple of \(h\); in \(\Gamma_1\) the gauge-field factor cancels the dependence on \(G\) at order \(\epsilon^2\) by (iii).

These are exact operator identities in (i), an exact finite-dimensional identity applied formally to the Hilbert--Schmidt fluctuations with a first-order statement in (ii), an exact finite-dimensional identity with a statement to second order in \(\epsilon\) and an exact trace identity in (iii), and a statement at leading order in the cutoff in (iv), with finite-matrix, exact symbolic and Monte Carlo computations.
The measure of the Gaussian integral selects neither the tuple nor the weights: the selection by \(S_h\) is the gauge in which the Faddeev--Popov operator is symmetric and half the Hessian of \(S_h\), gauge-invariant data do not depend on \(Y\) or \(h\), the one-loop effective action is affine in \(G\) at the order at which \(S_h\) selects and constant for \(h=\sqrt\xi\,w\), and the ghost factor alone returns \(S_h\) with the weights of the gauge function.
They do not treat the Lorentzian section beyond the indefiniteness in (i), orders beyond \(\epsilon^2\) in (iii), the constancy for \(h\) not a multiple of \(w\), other regularisations in (iv), gauge copies away from the first-order minimiser, the cubic term or a matter term, decide whether replica traces or entropies of the cut depend on \(h\), and close nothing in Problem~A.
```

The block equals `payload_src_r1.tex` (sha1 c7cb533c…), and the generator converts it to CRLF.

**Stale passages elsewhere.** None.
- The 196 closer ("The positive-definite form h and the selection by S_h are inputs") stays accurate.
- The 200 closer stays accurate.
- The appH L2295 sentence "the selection is the slice of the orbit cut out by the background gauge condition" is consistent with (i) and is refined by it, not contradicted.

## Verification scripts
| File | What it checks |
|---|---|
| `verify_288.py` (sha1 cefd8606…) | P1-P5, 94 checks with teeth; full output in `verify_288.out` |
| `make_payload_r1.py` (sha1 fa51159e…) | PRE pin, guards and controls, backslash survival, splice; output in `make_payload_r1.out` |
| `cert-r1.log` | out-of-repo compile certificate |

What P1-P5 cover:
- **P1 (finite-N algebra).** N = 3, 4; h random PD, η and δ. Checks M−M^T = ad_c and d²S/dt² = 2⟨g,Mg⟩ at generic Y. At a BFGS+Newton critical point, checks c = 0, M symmetric, finite-difference Hessian = 2M, and M ≥ 0 at the minimum. Teeth: asymmetry at generic Y; the ghost operator M_{Y,Y} does not reproduce d²S.
- **P2 (Myers fuzzy-sphere toy).**
  - gradient check of the toy action; stationarity of x = J; ker 𝖣_x = gauge directions;
  - on-shell independence (27 cases);
  - off-shell dependence (teeth);
  - the Nielsen identity (2 gauges);
  - B = +i ad_E;
  - O(ε²) scaling tables for 5 gauges: Γ_1 has no s² term at ε², while S_h and the ghost factor have one;
  - linear term O(ε³) for h ∝ δ (3 gauges) and O(ε²) nonzero otherwise (teeth: 2 gauges).
- **P3 (Feynman cancellation identity).** N = 3, 5, commuting x, R = (L+1)⁻¹. Checks the identity, linearised Noether, and the vanishing trace. Teeth: random E, and noncommuting x.
- **P4 (sympy).** Euclidean kernel = span(q), so F = 0. Teeth: the Lorentzian cone has a non-pure-gauge kernel.
- **P5 (tensor).** Monte Carlo of the cutoff tensor ∝ h (3 trials) plus the exact angular identity. Teeth: another cutoff is not ∝ h.

Reproduction pack, run from the repository root:
```
python proposals/288-a-fp-measure-selection/verify_288.py      # expect last line: SUMMARY: 94 PASS, 0 FAIL  (~1-2 min)
python proposals/288-a-fp-measure-selection/make_payload_r1.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/288-a-fp-measure-selection/appH-microscopic-proofs-spliced-r1.tex --probe "Popov structure of the Darboux" --probe "The ghost factor alone"
```

Expected invariants:
- P1a: `M - M^T = +ad_c` (err ≤ 1e-14).
- P2 on-shell: spread ≤ 1e-9.
- P2 Nielsen: fd = formula to 8 digits.
- P2 O(ε²) tables: Γ_1 s²-ratio ≥ 7; S_h and ghost s²-ratios 4.00.
- P2 lin/ε² for h=δ, ξ=1: 1.37e-1, 1.37e-2, 1.37e-3 (O(ε³)). For random h, ξ=0.6: → −0.408.
- P3: trace ≤ 1e-14.
- P5: rel ≤ 1e-2.

Kit lines:
```
payload guards: CLEAN   (23 CTRL-FIRED kit controls, + CTRL-FIRED backslash-survival, CTRL-FIRED label-vocabulary)
backslash-survival: CLEAN ; token counts src == payload for 12 escape-prone tokens ; label-vocabulary: CLEAN
PRE   sha1 8144b31ba4c0dbfc18103e0104f262da6f98c735  1615154 B
INS   sha1 83edfb9083c642f4ed40172d99598c0d67bf767d  8342 B  CRLF=69
POST  sha1 703515f9c7bdcea6e006ba754e3f37b144b12adc  1623496 B
anchor PRE line 2345, POST line 2414 ; payload POST lines 2345-2413 ; POST slice check: OK
CERT: rc=[0,0,0,0]; undefined 0; multiply defined 0; bibtex warnings 0; Overfull hbox total 0 (max 0.000pt); 657 pages;
      probes 1/1; git diff --check rc=0 with control FIRED; scratch removed; CERT PASS
```

POST = PRE + INS (1615154 + 8342 = 1623496), using the canonical splice before the anchor.

## Decisions Taken
- **Route.** I did not test whether a gauge-non-invariant measure quantity selects, as a new criterion. Instead I classified every measure-derived candidate: FP symmetry, Hessian/Gribov, on-shell FP, off-shell Γ_1, and the ghost factor alone. Reason: the brief asked to test them, and a classification shows the selection is a gauge-fixing. This narrows Problem A's open input to "which gauge-fixing", which is where a positive derivation must look. Rejected alternative: proposing ghost-determinant stationarity as the selection criterion. It is circular in h by (iv) and is cancelled in Γ_1 by (iii).
- **Scope of (iii).** Only the h = √ξ w constancy goes in the payload. The h ∝ w, any-ξ extension stays in the proposal, because its Weyl-calculus reflection argument is checked only on a symmetric-background toy.
- **(iv) regulator.** I chose the own-spectrum cutoff of the ghost operator, the natural one for ln det M, and recorded the regulator dependence explicitly, with teeth.
- **No citations.** The FP, Nielsen and Gribov structures are derived in the text, which avoids unverifiable literature claims.

## Milestone assessment
Routine. This is a conditional sub-lemma plus a bounded no-go. No critical-path step is derived.

## Status-label recommendation
Current critical path, re-derived from ch17 and the ledger: A, B, C, D1, E, F, G-derived and N. Affected label: Problem A, unchanged (OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL). No change is recommended.

## Author decision needed
None.

## Remaining open step
To close A the dictionary assumption must still be derived (A's Missing step). For the tuple sub-step, the hypotheses the no-go depends on are:
1. gauge invariance of the data;
2. one loop;
3. order ε²;
4. Euclidean section;
5. C = 0 and no matter;
6. class (ii);
7. formal traces / the own-spectrum regulator.

Forked avenues, ranked derivation-first:
1. **h-dependence of the cut's replica data (relaxes 1).** The cut is a covariant, non-invariant function of X. Compute the first-order dependence on h of the replica trace / entropy of the Y_h cut in the Gaussian state about X.
   - If it is h-independent at first order, h drops out of everything the dictionary consumes. That would be a positive derivation-grade result (SME A-1's decisive test).
   - It needs the state of the Gaussian action about X, which the Darboux paragraph lists as untreated.
2. **Uniformity in θ_0 (relaxes 5/6; 286 avenue 2).** Exclude θ_0-dependent forms at |θ_1| ≠ |θ_2|. Together with 200 (ii), this would make "covariant, configuration-independent" the only Euclidean choice, so h = δ is fixed by covariance alone.
3. **Constancy for h ∝ w, any ξ (relaxes the gauge restriction in (iii)).** Promote the reflection argument to a payload statement. If Γ_1 is constant exactly for h ∝ w and non-constant otherwise, that is a measure-side characterisation of the weight 200 chose.
4. **O(ε³) of Γ_1 and existence beyond first order (relaxes 3; 286 avenue 5 / SME A-2).**
   - Note: a G² coefficient at O(ε³) is linear in A, hence odd under A → −A, so it cannot give a minimum for both signs. Expect a no-go; listed low.
5. **Lorentzian section (relaxes 4; E-gated).** −Δ_K is indefinite, so there is no Gribov region. Lowest: the expected outcome is the same failure in a further class.

## Special instructions for the gatekeeper
Do not assert any of the following:
- that the measure derives h or Y;
- that the minimal background gauge is forced;
- that (iii)'s constancy extends beyond h = √ξ w, or beyond O(ε²);
- that (iv) is regulator-independent.

Re-check:
- the sign Tr(v M u) − Tr(u M v) = Tr(v[c,u]) (P1a prints "+ad_c" in the basis convention Mm[i,j] = Tr(B_i M B_j));
- the Fourier argument excluding c = λ1;
- the Schur-complement identity in (ii);
- the Nielsen derivation in (iii) (B = +i ad_E with T = i ad_X and G = −i h ad_Y; g² factor per the appH normalisation S_2 = (1/2g²)Tr(a𝖣a));
- the cyclicity argument of the cancellation, run at off-default N = 5 and with the R-function swapped;
- the tensor constant in (iv) via the substitutions v = θ_0k and z = h^{1/2}v.

Wording in (ii): "where Y = X at this order" relies on 196's statement that Y−X vanishes when C is constant.

This is ordinal 202, so the 3(a) full scan is due.
