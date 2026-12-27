# Proposal 288-a-fp-measure-selection, round 2

## Result

The mathematics is the same as in r1. This round applies the gatekeeper's corrected snippets 1-11 (review-r1.md, sha1 d279f521…) verbatim, modulo whitespace, and changes nothing else. The four statements are now tiered as follows.

- **(i) Exact operator identities, any signature for the algebra.**
  - M_{Y,X} = h ad_Y ad_X, and M − Mᵀ = ad_c with c = h[Y,X−Y].
  - For Darboux Y with X−Y HS, M is symmetric iff Y is S_h-critical.
  - d²S_h/dt² = 2Tr(gMg) for every Y. So at a critical point FP = ½ Hess, and the critical points are the Gribov copies on the h-orthogonal slice.
  - The minimiser is the smallest-S_h copy. The prescription stays an input.
- **(ii) Formal.** The finite-dimensional FP identity, applied to unregularised determinants, gives on-shell independence from Y, h and ξ.
  - It is explicitly not a statement about regularised determinants. With one proper-time cut-off per operator, the \LUV² terms depend on the gauge parameter even on stationary backgrounds (appH, sec:status-B, gauge-parameter paragraph).
  - Established at first order: in class (ii), Euclidean, on shell ⟺ F = 0. For F ≠ 0 the Gaussian quadratic action is not gauge invariant, which is the hypothesis of the item-198 paragraph that fails.
- **(iii) Formal.** These hold for formal traces, to O(ε²), Euclidean, C = 0, no matter:
  - the Nielsen identity;
  - Γ_1 is affine in G;
  - ℓ_A ≡ 0 for h = √ξ w, by cyclicity of the formal trace and the unitary-invariance identity Σ_k[X^k,E_k] = 0.
  - Whether a joint regularisation of the gauge-field and ghost factors keeps the cancellation is not examined.
- **(iv) Conditional.** With the supplied own-spectrum cutoff, on the Euclidean section (h positive definite), at leading order in Λ and second order in f, the ghost factor contains +cΛ²S_h with c > 0. This is circular in h and regulator-dependent.

**Scoped bounded no-go.** The measure of the Gaussian integral supplies no selection of Y or of h beyond the gauge function put into it. This holds only within these classes:
- formal gauge-invariant data;
- the formal one-loop Γ_1 at O(ε²), Euclidean, C = 0, class (ii);
- the ghost factor at leading Λ with the own-spectrum cutoff.

It does not cover regularised determinants, which are listed explicitly as untreated, nor any class beyond these. Problem A is unchanged.

## Target and status
- Problem A, the matrix-to-modular map (appH `sec:status-A`). Ledger, verbatim (L16-17): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." ch17:388 reads: "OPEN; CRITICAL PATH for the matrix-derived label." No discrepancy.
- Original target: derive Assumption~\ref{ass:dictionary}, via the error-controlled identification in A's Missing step.
- Sub-target: the selection of the Darboux tuple and of its weights h. Upstream items: 196, 198, 200.
- Classification: a PROGRAMME-CONDITIONAL sub-lemma plus a scoped bounded no-go. Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL.
- Current critical path (ch17 criterion): A, B, C, D1, E, F, G-derived, N.

## Source reading
Digest + targeted reads. The gatekeeper's full scan for ordinal 202 (review-r1, 30/30) covers this tree.
- I re-hashed live appH: 8144b31ba4c0dbfc18103e0104f262da6f98c735 / 1615154 B. It matches the pin, so I did not abort.
- In this round I re-read:
  - appH L2265-2300, the weights paragraph. It contains the "quadratic action is invariant under the linearised gauge transformations" hypothesis that snippet 3 points to;
  - appH L5085-5090, the gauge-parameter paragraph. It is inside `sec:status-B` (Problem B starts at L2354, label at L2355; Problem C starts at L5765);
  - namcg-book7.tex:55 (`\newcommand{\LUV}{\Lambda_{\mathrm{UV}}}`).
- `label_index.py sec:status-B`: defined once, at appH:2355.

## Research and reasoning
The derivations of r1 (§ Research and reasoning of proposal-r1.md) are unchanged. The gatekeeper re-derived (i)-(iv) independently. Below, each review finding and how it was addressed.

**R1 (major, tiering).** Addressed by snippets 2, 3 (second sentence), 4, 7, 8, 9 and 11.
- (ii) now says the FP identity is applied formally to unregularised determinants. It also records that per-operator proper-time cut-offs give a gauge-parameter-dependent \LUV² term on stationary backgrounds. The pointer is to the Problem-B gauge-parameter paragraph, where (3+α)/6 ρR depends on α on 𝔍 = 0 backgrounds.
- (iii) now says "applied formally", "by cyclicity of the formal trace" and "the formal Γ_1".
- The (iv) closing clause flags joint regularisation as unexamined.
- The tier sentence and the scope sentence name regularised determinants as untreated.

I agree with R1. M_{x,x} = √ξ L has no bounded inverse on HS fluctuations, the traces in (iii) are not trace class, and the payload's own (iv) shows that a regulated ghost factor carries Λ²S_h. So "exact" was too strong for (ii) and (iii) as statements about the infinite-dimensional objects.

**R2 (major, overclaim).** Addressed by snippet 10.
- The headline now reads "Within these statements the measure of the Gaussian integral supplies no selection … beyond the gauge function put into it".
- "formal" now qualifies the gauge-invariant data and the one-loop effective action.
- This is correct: (iv) shows the ghost factor does select, with the weights put into the gauge function. That is a circular selection, not "no selection".

**R3 (minor, Noether form).** Addressed by snippets 5, 6 and 7.
- With E_k = ∂S/∂X^k, unitary invariance δX^k = i[g,X^k] gives Σ_k Tr(E_k i[g,X^k]) = 0 for all g, i.e. Σ_k[X^k,E_k] = 0. This is the unweighted, index-correct form.
- At first order, with E(x) = 0, Σ_k[x^k,E_k^{(1)}] = 0.
- The display indices are now x^k, matching ad_{x^μ} elsewhere.

**R4 (minor).** Addressed by snippet 3 (first sentence). It names the L2296 hypothesis (gauge-invariant quadratic action), which fails for F ≠ 0.

**R5 (minor, g² factor).** Addressed by snippet 1: "the operator 𝖣 of S_2". This fixes 𝖣_X as appH's 𝖣 in S_2 = (1/2g²)Σw Tr(a𝖣a). With it, 𝖣T u = i[Ẽ_k,u] = i g²[E_k,u] holds, as in the gatekeeper's A11 check.

**R6 (minor, (iv) scope).** Addressed by snippet 8: "On the Euclidean section, with the supplied cutoff". On the Euclidean section the √det h in the tensor constant requires h positive definite, and the cutoff is named as supplied.

**Check of the snippets for concrete errors.** I found none.
- Snippet 3's first sentence attributes the gauge-invariance hypothesis to "the paragraph on the dependence of the cut on the weights". That paragraph is the one titled "Dependence of the Darboux-tuple cut on the weights" (appH L2265). Its sentence at L2296 states exactly that hypothesis.
- Snippet 3's second sentence cites the Problem-B paragraph "Gauge parameter and gauge function in the comparison of \(G_T\) with \(G_A\)" (L5085, inside sec:status-B). That paragraph's operators are the Poisson-limit operators, not the finite-matrix operators of (ii). The phrase "as in" correctly marks the dependence as an instance of the same phenomenon, not a transfer of the coefficient. "Stationary" there means 𝔍 = 0, the Poisson limit of the tree-level equation of motion. This is consistent.
- Snippets 5 and 6 change only index placement. Snippet 7's first-order statement follows from E(x) = 0, which holds because x is Darboux with constant commutators.

## Claim classification
| Claim | Class |
|---|---|
| M_{Y,X} − M_{Y,X}^T = ad_c, c = h[Y,X−Y] | established identity (exact, any signature) |
| symmetric ⟺ S_h-critical (Darboux Y, X−Y HS) | established (Weyl-calculus Fourier argument) |
| d²S_h/dt² = 2Tr(gMg) for all Y; Hessian = 2M at critical points; critical points = Gribov copies on the h-orthogonal slice | established identity |
| minimiser = smallest-S_h copy | established reformulation; the prescription is an input |
| −Δ_K positive (Euclidean); indefinite symbol for h = η | established |
| on-shell Y-, h- and ξ-independence of Γ_1 and of gauge-invariant expectations | **formal** (finite-dimensional FP identity applied to unregularised determinants); fails for per-operator proper-time cut-offs at \LUV² (sec:status-B) |
| first-order on shell ⟺ F = 0 (Euclidean, class (ii)) | established (first order) |
| Nielsen identity; B_X = 𝖣_X T_X = (i g²[E_k,·])_k with 𝖣 the operator of S_2 | established in finite dimensions; **formal** for HS fluctuations |
| Γ_1 affine in G at O(ε²), no isolated critical point | **formal** (formal traces); second order in ε; Euclidean, C=0, class (ii) |
| ℓ_A ≡ 0 for h = √ξ w, any function of L in place of L⁻¹ | **formal** trace identity (cyclicity of the formal trace + Σ_k[X^k,E_k]=0) |
| joint regularisation keeps the cancellation in (iii)/(iv) | unresolved (stated as not examined) |
| ghost factor ⊃ +cΛ²S_h | conditional: supplied own-spectrum cutoff, Euclidean, h positive definite, leading Λ, second order in f; circular in h |
| constancy for h ∝ w at general ξ (proposal only) | conjecture with toy evidence; not in payload |
| measure supplies no selection of Y or h beyond the gauge function | **scoped bounded no-go**, only within formal gauge-invariant data, formal Γ_1 at O(ε²) (Euclidean, C=0, class (ii)) and the ghost factor at leading Λ (own-spectrum cutoff). Regularised determinants are excluded and listed as untreated |
| measure fixes h or Y | unresolved |

Tiering in the payload's closing sentence: exact operator identities in (i); in (ii) an exact finite-dimensional identity applied formally, plus a first-order statement; in (iii) an exact finite-dimensional identity applied formally, a second-order statement and a trace identity for formal traces; in (iv) a statement at leading order in the cutoff.

## Proposed changes
**File:** `chapters/appH-microscopic-proofs.tex`. The placement is the same as in r1: one paragraph inserted directly before the unique anchor `\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated` (PRE L2345), right after the closer of the item-200 paragraph "...decide whether replica traces or entropies of the cut depend on \(h\), and close nothing in Problem~A.". The generator asserts this adjacency.

- Nothing is replaced and all existing text is kept.
- There are no new labels, citations or bib changes.
- References: `\eqref{eq:Smatrix}` (ch03:143) and `\ref{sec:status-B}` (appH:2355), both verified. The macro `\LUV` is defined at namcg-book7.tex:55.

**Delta from r1:** exactly snippets 1-11 of review-r1, 13 replacements. The generator applies them, asserts each original occurs once, and checks that reverse substitution restores r1 modulo whitespace (with a positive control).

```latex
\paragraph{The Faddeev--Popov structure of the Darboux-tuple selection (derivation within the class; not closure).}
Keep the notation of the three preceding paragraphs, with Equation~\eqref{eq:Smatrix} at \(C_{\mu\nu\lambda}=0\) and no matter term.
For a tuple \(Y\) and coordinate matrices \(X\), take the Gaussian integral over the fluctuations \(\mathsf a\) about \(X\) with the gauge function \(G_h(\mathsf a)=h_{\mu\nu}[Y^\mu,\mathsf a^\nu]\) about \(Y\), the gauge term of the preceding paragraph and the linearised gauge transformations \(\mathsf a=T_X\mathsf u\), \((T_X\mathsf u)^\nu=\mathrm i[X^\nu,\mathsf u]\).
Its Faddeev--Popov operator and one-loop effective action are
\[
  M_{Y,X}\mathsf u=h_{\mu\nu}\,[Y^\mu,[X^\nu,\mathsf u]],\qquad
  \Gamma_1[Y;X]=\tfrac12\ln\det\bigl(\mathsf D_X+\xi^{-1}G_h^{*}G_h\bigr)-\ln\det M_{Y,X},
\]
with \(\mathsf D_X\) the operator \(\mathsf D\) of \(S_2\) about \(X\), up to a constant that depends on \(\xi\) only.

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

(ii) \emph{Gauge-invariant data.} If \(X\) is stationary, \(\mathsf D_X\) annihilates the range of \(T_X\), and the finite-dimensional Faddeev--Popov identity, applied formally to the unregularised determinants, gives, for every \(Y\), \(h\) and \(\xi>0\) with \(M_{Y,X}\) invertible,
\[
  \Gamma_1[Y;X]=\tfrac12\ln\det{}'\mathsf D_X-\tfrac12\ln\det\bigl(T_X^{*}T_X\bigr),
\]
with \(\det'\) on the orthogonal complement of the range of \(T_X\), independent of \(Y\) and \(h\); so are the expectation values of gauge-invariant functions.
In the class of (ii) of the Darboux-tuple paragraph, at first order, the equation of motion reads \(K_w^{\gamma\alpha}\partial_\gamma F_{\alpha\beta}=0\) with \(K_w=\theta_0^{\mathrm T}w\,\theta_0\); on the Euclidean section \(K_w\) is positive definite and, with \(\mathrm dF=0\), the only square-integrable solution is \(F=0\), where \(Y=X\) at this order.
For \(F\neq0\) the Gaussian integral about \(X\) is therefore taken off shell: its quadratic action is not invariant under the linearised gauge transformations, as the independence of the weights of a background gauge term in the paragraph on the dependence of the cut on the weights assumes, and the identity does not apply to it.
With one proper-time cut-off per operator the terms of order \(\LUV^2\) depend on the gauge parameter even on stationary backgrounds, as in the paragraph on the gauge parameter in the comparison of \(G_T\) with \(G_A\) in Section~\ref{sec:status-B}, so the independence holds for the formal determinants only.

(iii) \emph{One loop off shell.} On the Euclidean section let \(\mathsf P=\mathsf D_X+\xi^{-1}G_h^{*}G_h\) and \(B_X=\mathsf D_XT_X\), which by gauge invariance of the action is \(\mathsf u\mapsto(\mathrm ig_{\mathrm{YM}}^2[E_k,\mathsf u])_k\), with \(E_k\) the derivative of the action with respect to \(X^k\).
For a family \(Y_t\), with \(\dot G_h\) the derivative of the gauge function, the finite-dimensional identity, applied formally,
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
  \sum_k\operatorname{Tr}\bigl(L^{-1}\mathrm{ad}_{E_k}L^{-1}\mathrm{ad}_{[G,x^k]}\bigr)
  =\operatorname{Tr}\bigl(L^{-1}\mathrm{ad}_{\sum_k[x^k,E_k]}L^{-1}\mathrm{ad}_G\bigr)=0,
\]
by cyclicity of the formal trace, because the \(\mathrm{ad}_k\) commute with each other and with \(L\) and, by unitary invariance of the action, \(\sum_k[X^k,E_k]=0\) holds identically, so that \(\sum_k[x^k,E_k]=0\) at first order; the same holds with \(L^{-1}\) replaced by any function of \(L\), so for this gauge the formal \(\Gamma_1\) is constant on the orbit at order \(\epsilon^2\).

(iv) \emph{The ghost factor alone.} By covariance \(\ln\det M_{Y,X}=\ln\det M_{x,X'}\) with \(X'=e^{-\mathrm i\epsilon G}Xe^{\mathrm i\epsilon G}=x+f\), and \(M_{x,X'}=M_{x,x}+h_{\mu\nu}\mathrm{ad}_{x^\mu}\mathrm{ad}_{f^\nu}\) exactly.
In the Weyl calculus of \(x\) the diagonal of \(\mathrm{ad}_f\) vanishes, so the term of first order in \(f\) is zero and the term of second order is
\[
  -\tfrac12\operatorname{Tr}\bigl((M_{x,x}^{-1}h_{\mu\nu}\mathrm{ad}_{x^\mu}\mathrm{ad}_{f^\nu})^2\bigr).
\]
On the Euclidean section, with the supplied cutoff \(k_\alpha K^{\alpha\beta}k_\beta\le\Lambda^2\) on the spectrum of \(M_{x,x}=-\Delta_K\),
\[
  \int_{k\cdot Kk\le\Lambda^2}\frac{(h\theta_0k)(h\theta_0k)^{\mathrm T}}{(k\cdot Kk)^2}\,\mathrm d^4k
  =\frac{\pi^2\Lambda^2}{4\,|\det\theta_0|\sqrt{\det h}}\;h ,
\]
and the nonplanar part is of lower order by the Riemann--Lebesgue lemma, so for rapidly decreasing \(f\) the part of order \(\Lambda^2\) of the term of second order in \(f\) of \(-\ln\det M_{Y,X}\) is \(c\,\Lambda^2S_h[Y;X]\) with \(c>0\).
Stationarity of the ghost factor on the orbit thus returns, at leading order in \(\Lambda\), the selection by \(S_h\) with the weights of the gauge function, while a cutoff on \(k\cdot K'k\) with \(K'\) not a multiple of \(K\) gives a tensor that is in general not a multiple of \(h\); in the formal \(\Gamma_1\) the gauge-field factor cancels the dependence on \(G\) at order \(\epsilon^2\) by (iii), and whether a joint regularisation of the two factors keeps this cancellation is not examined.

These are exact operator identities in (i), an exact finite-dimensional identity applied formally to the Hilbert--Schmidt fluctuations with a first-order statement in (ii), an exact finite-dimensional identity applied formally, with a statement to second order in \(\epsilon\) and a trace identity for formal traces in (iii), and a statement at leading order in the cutoff in (iv), with finite-matrix, exact symbolic and Monte Carlo computations.
Within these statements the measure of the Gaussian integral supplies no selection of the tuple or of the weights beyond the gauge function put into it: the selection by \(S_h\) is the gauge in which the Faddeev--Popov operator is symmetric and half the Hessian of \(S_h\), formal gauge-invariant data do not depend on \(Y\) or \(h\), the formal one-loop effective action is affine in \(G\) at the order at which \(S_h\) selects and constant for \(h=\sqrt\xi\,w\), and the ghost factor alone returns \(S_h\) with the weights of the gauge function.
They do not treat the Lorentzian section beyond the indefiniteness in (i), regularised determinants in (ii) and (iii), orders beyond \(\epsilon^2\) in (iii), the constancy for \(h\) not a multiple of \(w\), other regularisations in (iv), gauge copies away from the first-order minimiser, the cubic term or a matter term, decide whether replica traces or entropies of the cut depend on \(h\), and close nothing in Problem~A.
```

The block equals `payload_src_r2.tex` (sha1 7e28263c089fa4a52ffb6f06e5fd20d3d2dc1e9d, 9309 B, LF). The generator converts it to CRLF.

**Stale passages elsewhere.** None. The 196 and 200 closers and the L2295 sentence stay accurate (see r1).

## Verification scripts
| File | sha1 | What it checks |
|---|---|---|
| `verify_288.py` | cefd8606eb587a3e84c020cf5be3de5402598c9f | Unchanged from r1. P1-P5, 94 checks with teeth. The mathematics did not change in r2. |
| `make_payload_r2.py` | 0d7ef776609144e30fe906972b64c36c776bca21 | Pins review-r1.md (d279f521…) and payload_src_r1.tex (c7cb533c…). Parses snippets 1-11 from the pinned review and applies them modulo whitespace, each original exactly once. Checks nothing-else-changed by reverse substitution, with a control. Checks that snippet 3's sentences sit on separate source lines. Then: PRE pin, kit guards and controls, backslash survival with control, 14 token counts, label vocabulary with control, \LUV / sec:status-B resolution with control, splice, and an independent replace check. |
| `make_payload_r2.out` | | generator output |
| `cert-r2.log` | | out-of-repo compile certificate |

Reproduction pack, run from the repository root:
```
python proposals/288-a-fp-measure-selection/verify_288.py         # expect: SUMMARY: 94 PASS, 0 FAIL (unchanged)
python proposals/288-a-fp-measure-selection/make_payload_r2.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/288-a-fp-measure-selection/appH-microscopic-proofs-spliced-r2.tex --probe "Popov structure of the Darboux" --probe "The ghost factor alone" --probe "With one proper-time cut-off per operator"
```

Kit lines (from `make_payload_r2.out` and `cert-r2.log`):
```
review-r1.md sha1 d279f521df97cc6341a83479f18d7032bb5fce6a (pinned); payload_src_r1.tex sha1 c7cb533cde47f798611f0e847b17af80d46d0609
parsed 13 replacements from snippets 1-11
applied: each original exactly once (r1 and running text)
nothing-else-changed: reverse substitution restores r1 modulo whitespace
CTRL-FIRED nothing-else-changed
snippet 3: two sentences on separate source lines
payload_src_r2.tex sha1 7e28263c089fa4a52ffb6f06e5fd20d3d2dc1e9d  9309 B
payload guards: CLEAN   (23 kit CTRL-FIRED)
backslash-survival: CLEAN ; CTRL-FIRED backslash-survival
token counts src == payload for 14 escape-prone tokens (incl. \LUV, \ref{sec:status-B})
label-vocabulary: CLEAN ; CTRL-FIRED label-vocabulary
LUV/sec:status-B resolution: CLEAN (\LUV defined once; sec:status-B defined once) ; CTRL-FIRED LUV/sec:status-B resolution
PRE   sha1 8144b31ba4c0dbfc18103e0104f262da6f98c735  1615154 B
INS   sha1 e88457930c6666df6b10ac8d8a031bcc20fd1e4b  9380 B  CRLF=70
POST  sha1 3552ebc1bc3d6b6e88642783537b4ff11c4de7d0  1624534 B
anchor PRE line 2345, POST line 2415 ; payload POST lines 2345-2414
POST slice check: OK; independent replace(anchor, INS+anchor) == POST
CERT: rc=[0,0,0,0]; undefined citations 0, undefined references 0, multiply defined 0; bibtex warnings 0;
      Overfull hbox total 0, >2.0pt 0, max 0.000pt; 657 pages; probes 1/1/1;
      git diff --check rc=0, control FIRED; scratch trees removed; CERT PASS
```

The byte arithmetic checks out:
- POST = PRE + INS: 1615154 + 9380 = 1624534.
- INS = 9309 B of LF source + 69 CR + one blank CRLF line (2 B).

## Decisions Taken
- **Snippets applied verbatim.** I applied the review's corrected snippets 1-11 without alteration, after checking each for concrete errors (none found; see Research and reasoning).
- **R1 accepted.** Formality is the correct tier for (ii) and (iii) on HS fluctuations. Reason: a joint regulator is exactly the open avenue that could turn the measure into a selection mechanism. Labelling (ii) and (iii) "exact" would have hidden the hypothesis the no-go depends on, against the no-go-is-a-fork directive.
- **R2 accepted.** The scoped headline names the circular selection of (iv). This keeps the "gauge function put into it" input visible as the place a positive derivation must supply.
- **Generator design.** The snippets are parsed from the sha1-pinned review rather than retyped. This removes transcription drift, which has bitten this pipeline before.
- **Third cert probe.** I added a cert probe on the new snippet-3 sentence so that the `\ref{sec:status-B}` and `\LUV` line is shown to typeset.

## Milestone assessment
Routine. This is a PROGRAMME-CONDITIONAL sub-lemma plus a scoped bounded no-go. No critical-path step is derived.

## Status-label recommendation
Current critical path (ch17 criterion and ledger): A, B, C, D1, E, F, G-derived, N. The only affected label is Problem A, and it is unchanged (OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL). No change is recommended.

## Author decision needed
None.

## Remaining open step
To close A, the dictionary assumption (A's Missing step) must still be derived. For the tuple sub-step, the scoped no-go depends on these hypotheses:
- gauge invariance of the data;
- formal (unregularised) determinants and traces;
- one loop;
- O(ε²);
- the Euclidean section;
- C = 0 and no matter;
- class (ii);
- the own-spectrum cutoff in (iv).

Ranked open avenues, as recorded by review-r1 and adopted here (derivation-first):
1. **h-dependence of the replica data of the cut in the Gaussian state about X.** This relaxes gauge invariance of the data and is the decisive test. If the data are h-independent, h drops out of what the dictionary consumes. It needs the state of the Gaussian action about X.
2. **Uniformity in θ₀ at |θ₁| ≠ |θ₂|.** This relaxes class (ii) and covariance. Together with 200 (ii) it would fix h = δ by covariance alone.
3. **Constancy for h ∝ w at any ξ.** This promotes the reflection argument (proposal-r1, observation (b)) to a payload statement. It would give a measure-side characterisation of 200's weight.
4. **Regularised Γ_1.** This relaxes formality and is newly exposed by R1. A joint regulator for which the Λ²-dependence on G in (iv) does not cancel would turn the measure into a selection mechanism. It needs an author-sanctioned regulator, so its value is uncertain.
5. **O(ε³) and beyond.** Expected to be a no-go, because the G² term is odd in A.
6. **Lorentzian section.** E-gated; lowest.

## Special instructions for the gatekeeper
- Do not assert that the measure derives h or Y, that the minimal background gauge is forced, or that (ii) or (iii) hold for regularised determinants.
- Do not assert that the constancy in (iii) extends beyond h = √ξ w or beyond O(ε²), or that (iv) is regulator-independent.
- Re-check:
  - that the delta r1 → r2 is exactly snippets 1-11 (generator: parse from pinned review, reverse substitution, control);
  - that `\ref{sec:status-B}` resolves to the Problem B section containing the gauge-parameter paragraph at L5085;
  - that "the paragraph on the dependence of the cut on the weights" identifies the L2265 paragraph;
  - the cert line, PRE/INS/POST, and the POST arithmetic.
- No re-scan is needed: appH is still at 8144b31b….
