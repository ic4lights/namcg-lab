# IMPORTED DRAFT - held verbatim for the pipeline

- Pasted by the author, 2026-12-31, with the instruction "analyze for inclusion".
- Stated provenance inside the draft: parallel workspace branch `remote/grok`
  (underlying commit 2de51a3), revision round 2, written against `local/gpu` at 9fe9941.
- UNTRUSTED CONTENT. The `verify_A_cut.py` it references lives in the parallel
  workspace, is not in this repository, and was NOT run. Do not execute anything
  from this file.
- Duplication/inclusion analysis: `reports/import-review-every-order-cut-20261231.md`
  (verdict: section 3 duplicates the integrated 342 result, ordinal 239; sections
  1, 2, 4 and eq. (6) are new relative to the tree).
- Route per the CLAUDE.md import rule: branch/foreign-original mathematics goes
  through the normal researcher -> gatekeeper -> integrator pipeline, per-block,
  after EOL normalization and manuscript-spelling match. Do not import directly.

---

# Problem A: the dressed symbol and the dressed cut at every perturbative order

Revision: round 2. Base manuscript: `local/gpu` at `9fe9941fe3667b3421735b2e8d08b0d5131148c2`. Working branch: `remote/grok`, whose underlying commit remains `2de51a3705e547e9d5d40f5674f06d26688a058d`. Line numbers below refer to `9fe9941`.

## Target and status

- Chapter 17, `sec:ch17-done`, item 1: Problem A requires Assumption `ass:dictionary` to be derived, or the other chains to be re-derived without it.
- Appendix H, `sec:status-A`, L16-17: **Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.**
- Route (b), sub-problem 1, requires constructing the Presentation-A algebra of `def:rhoD` on nonconstant backgrounds, with its slice, canonical momenta, state and centre (Appendix H, L3845-3862). Neither sub-problem by itself meets Problem A.

The recorded dressed cut (Appendix H, L3577-3588) has only its first derivative at \(\varepsilon=0\). The accepted review of proposal 341 (L104) ranks the second-order cut as the most promising next step. Proposals 339, 340 and 341 leave that cut open.

## Summary

Within the constant-\(\theta_0\) Darboux class, the dressed coordinate symbol has an explicit nested Moyal-commutator formula at every order. The corresponding dressed cut also has a recursive boundary formula at every order. At second order the cut is an explicit integral over the original boundary. These are perturbative extensions of two ingredients of the lift. No status change is proposed.

## 1. Dressed symbol at every order

Use the notation of Appendix H, L3702-3718:
\[
X^\mu=x^\mu+\varepsilon\,\theta_0^{\mu\alpha}A_\alpha,\qquad
\sigma^\mu=E^{-1}\star X^\mu\star E,\qquad
E=\exp_\star(\mathrm i\varepsilon G).
\]
Let \(\theta_0\) be constant, real and antisymmetric, and let \(A_\alpha\) and \(G\) be real polynomials independent of \(\varepsilon\). Define
\[
\mathcal D g=\mathrm i[g,G]_\star,\qquad
w^\mu=\theta_0^{\mu\alpha}\partial_\alpha G.
\]
All expressions in this section are formal power series in \(\varepsilon\). Conjugation gives
\[
\sigma^\mu=\sum_{k\ge0}\frac{\varepsilon^k}{k!}\mathcal D^k
\left(y^\mu+\varepsilon(\theta_0 A)^\mu\right),
\]
where the resulting polynomials are written in the spectral coordinates \(y\). Since \(\mathcal D y^\mu=-w^\mu\), the coefficients of \(\sigma^\mu=y^\mu+\sum_{n\ge1}\varepsilon^n s_n^\mu\) are
\begin{equation}
s_n^\mu=\frac{\mathcal D^{n-1}}{n!}
\left(n\,(\theta_0 A)^\mu-w^\mu\right),\qquad n\ge1.
\tag{1}
\end{equation}
Every coefficient is a finite polynomial and retains all Moyal terms. For \(n=1\), \(s_1=v=\theta_0(A-\partial G)\). For \(n=2\),
\[
s_2^\mu=\mathrm i\,\theta_0^{\mu\alpha}[A_\alpha,G]_\star
-\frac{\mathrm i}{2}[w^\mu,G]_\star=h^\mu,
\]
which is the recorded second-order symbol. For \(n=3\),
\[
s_3^\mu=\frac16\,\mathcal D^2\left(3(\theta_0 A)^\mu-w^\mu\right).
\]
Equation (1) is the standard expansion of conjugation applied to this dressing; its use here is to supply every coefficient needed by the cut below.

## 2. Transport of the dressed cut

Let \(R\subset\mathbb R^d\) be an open region with smooth boundary, and let \(n\) be its outward normal. Define
\[
R_\varepsilon=\{y:\sigma_\varepsilon(y)\in R\},\qquad
I(\varepsilon)=\int_{R_\varepsilon} f(y)\,dy,\qquad f=\bar\phi\psi,
\]
with the same measure as in Appendix H, L3583-3587. Let \(f\) be smooth and compactly supported.

For a finite expansion, assume that the actual real symbol exists and is jointly smooth for small \(\varepsilon\), on a neighbourhood of \(\operatorname{supp}f\), with the formal coefficients (1). Compact support means that this is a local assumption. The formal series alone does not establish existence, convergence or self-adjointness.

At \(\varepsilon=0\), \(D_y\sigma\) is the identity, so it remains invertible near the support for small \(\varepsilon\). Define
\[
V_\varepsilon=(D_y\sigma_\varepsilon)^{-1}\partial_\varepsilon\sigma_\varepsilon .
\]
Its coefficients \(V_\varepsilon=\sum_{m\ge0}\varepsilon^m V_m\) are determined by
\begin{equation}
V_m=(m+1)s_{m+1}
-\sum_{k=1}^{m}(D_y s_k)\,V_{m-k}.
\tag{2}
\end{equation}

For a smooth function \(F(\varepsilon,y)\) supported in one fixed compact set for small \(\varepsilon\), put
\[
Q[F](\varepsilon)=\int_{\mathbb R^d}F(\varepsilon,y)\,
\mathbf 1_R(\sigma_\varepsilon(y))\,dy.
\]
The chain rule gives
\(\partial_\varepsilon[\eta(\sigma_\varepsilon(y))]
=V_\varepsilon\cdot\nabla_y[\eta(\sigma_\varepsilon(y))]\)
for smooth \(\eta\). Integration by parts, followed by approximation of the indicator, yields
\begin{equation}
\frac{d}{d\varepsilon}Q[F]
=Q\left[\partial_\varepsilon F-\operatorname{div}(F V_\varepsilon)\right].
\tag{3}
\end{equation}

To justify the passage to the indicator locally, multiply the deformation \(\sigma_\varepsilon-y\) by a smooth compactly supported cutoff equal to one near the support of \(F\). For small \(\varepsilon\), the resulting map is a global smooth diffeomorphism, since the deformation and its derivative are uniformly small. Changing variables under this modified map turns the integral into an integral over the fixed region \(R\). The resulting integrand is smooth, and the modification does not change the integral. This also shows that no condition on whether \(v\) is transverse to \(\partial R\) is needed.

## 3. Explicit second-order cut

From (2),
\[
V_0=v,\qquad V_1=2h-(v\cdot\nabla)v .
\]
The first application of (3) to the fixed function \(f\) uses the density
\[
F^{(1)}=-\operatorname{div}(fV_\varepsilon).
\]
Differentiating again,
\[
F^{(2)}=-\operatorname{div}(f\,\partial_\varepsilon V_\varepsilon)
-\operatorname{div}(F^{(1)}V_\varepsilon).
\]
At zero,
\[
F^{(2)}(0,y)=
\operatorname{div}\left[
-f\left(2h-(v\cdot\nabla)v\right)
+v\,\operatorname{div}(fv)
\right].
\]
Therefore
\begin{equation}
I(\varepsilon)=
\int_R f\,dy
-\varepsilon\int_{\partial R}f\,v\cdot n\,dS
+\varepsilon^2\int_{\partial R}B\cdot n\,dS
+O(\varepsilon^3),
\tag{4}
\end{equation}
where
\begin{equation}
B=\frac12\left\{
v\,\operatorname{div}(fv)
-f\left[2h-(v\cdot\nabla)v\right]
\right\}.
\tag{5}
\end{equation}
The linear term is exactly the recorded boundary-transport formula.

Compared with the same calculation for the first-order map \(y+\varepsilon v\), the dressed cut contains the additional term \(-\varepsilon^2\int_{\partial R}f\,h\cdot n\,dS\). The remaining quadratic terms come from moving the boundary and from the change of measure.

### Dependence of the test function on the background

If \(f_\varepsilon=f_0+\varepsilon f_1+\varepsilon^2 f_2+O(\varepsilon^3)\) is itself a given smooth function with common compact support, apply (4) term by term:
\begin{equation}
[\varepsilon^2]\,I(\varepsilon)=
\int_R f_2\,dy
-\int_{\partial R}f_1\,v\cdot n\,dS
+\int_{\partial R}B[f_0]\cdot n\,dS.
\tag{6}
\end{equation}
This separates the fixed-cut change, the mixed change and the change of the cut. It does not compute the background dependence of a state.

## 4. Every order is a boundary integral

Set \(F^{(0)}=f\), and iterate
\[
F^{(k+1)}=\partial_\varepsilon F^{(k)}
-\operatorname{div}\left(F^{(k)}V_\varepsilon\right).
\]
Define vector fields
\begin{equation}
W_1=-fV_\varepsilon,\qquad
W_{k+1}=\partial_\varepsilon W_k
-\left(\operatorname{div}W_k\right)V_\varepsilon.
\tag{7}
\end{equation}
By induction, \(F^{(k)}=\operatorname{div}W_k\) for every \(k\ge1\). Hence
\begin{equation}
[\varepsilon^k]\,I(\varepsilon)
=\frac1{k!}\int_{\partial R}W_k(0,y)\cdot n\,dS,
\qquad k\ge1.
\tag{8}
\end{equation}
Equations (1), (2), (7) and (8) determine every coefficient of the fixed-test-function dressed cut without inverting \(\sigma_\varepsilon\). If the actual symbol is smooth, this holds through any finite order. Otherwise (7) and (8), computed with the formal series, define the corresponding formal boundary coefficients.

## 5. Verification and scope

`verify_A_cut.py` checks (1) against the intertwining equation \(E\star\sigma=X\star E\) through third order for cubic polynomials with nonzero higher Moyal terms. For a separate quadratic dressing, it compares the recursive cut with an independently computed inversion and change of variables through fourth order. It also checks (4) on a unit disk, where the first-order change vanishes for the chosen rotational displacement while the second-order change does not.

The result concerns the spectral cut \(1_{\sigma^{-1}(R)}(J^Y)\) of the commuting dressed tuple. It does not extend the cut of the bare noncommuting coordinates \(X\), and it does not control the difference between the two operators recorded in proposal 341. It supplies neither canonical momenta nor a prepared state nor a centre beyond first order, and it does not identify the cut with \(\partial M\). Proposals 330-332 discuss different questions about which induced density is meant on a slice or in the ambient label space; equation (4) keeps the flat measure and the cut definition of Appendix H, L3577-3588.

The Darboux tuple and its selection remain inputs. Problem A remains **OPEN**, **CRITICAL PATH** for the matrix-derived label, and **PROGRAMME CONDITIONAL**. Problem G-derived likewise remains open. Spacetime remains emergent.

Suggested disposition: consider recording equations (1), (4)-(5) and (8) as a bounded extension of the dressed cut. No manuscript edit is included.