# Proposal 286-a-weight-free-selection, round 2

Revision of r1 in response to `review-r1.md` (sha1 96fbfa8d3bf50b484349cd4c31a1a68841497e7f; verdict ACCEPT WITH
REQUIRED REVISIONS, OPEN 0/1). r2 changes nothing except the two corrected snippets of that review (M1 and m1),
applied verbatim, plus the regenerated payload, splice, cert and the restated pack. The r1 bytes (INS 2b777ab5... /
7003 B, POST ca2a83df... / 1607280 B) are superseded and must not be integrated.

## Response to review-r1

| Finding | Severity | Action in r2 |
|---|---|---|
| M1: (i) last sentence false for w = eta and for negative multiples; contradicts (iv) | major (required) | Applied the gatekeeper snippet verbatim. "...for some \(\xi>0\) are the multiples of \(w\); by the scale invariance of the preceding paragraph they select one tuple." becomes "...for some \(\xi>0\) are the nonzero multiples of \(w\); on the Euclidean section the positive ones are positive definite and, by the scale invariance of the preceding paragraph, select one tuple." |
| m1: the determinant alone gives c^4 = 1 | minor (recommended) | Applied verbatim: "The determinant and the connectedness of the identity component make the factor \(1\)," |
| m2: the ghost operator carries h in general | minor (optional) | No change, as the review allows. The sentence refers to S_2 of the quadratic-fluctuations paragraph (L1334 gauge choice), where the ghost weights are w. |
| m3: closer wording on theta_0-dependent forms | minor (optional) | No change. The review finds the wording accurate at first order. |

**Snippet check (no concrete error found).**
- M1: the cancellation criterion gives h = c w with c = +-sqrt(xi) and xi > 0. The admissible set is therefore
  exactly the nonzero real multiples of w, so "nonzero multiples" is correct.
- M1, Euclidean clause: on the Euclidean section w = delta, so c w is positive definite iff c > 0. The scale
  invariance of the weights paragraph (positive factor, positive-definite h) then makes all of them select one
  tuple. For w = eta the sentence no longer claims a selection, which is consistent with (iv).
- m1: R^T h R = c(R) h gives det(R)^2 det h = c^4 det h, so c^4 = 1. c(R) is continuous with c(1) = 1, and
  c(R) is in {+1, -1}, so on the connected identity component c = 1. Also correct as stated for SO(3,1), since
  the identity component SO^+(3,1) is connected and the paragraph restricts to the identity component.

Both snippets are applied without alteration. `make_payload_r2.py` asserts each snippet occurs verbatim exactly
once in the hash-pinned review, applies each exactly once to the hash-pinned r1 source, and asserts that undoing
the two edits recovers the r1 source byte for byte.

## Result

On the Euclidean section and at first order, the action fixes the selection weight h of the Darboux-tuple
selection as h = delta, up to the factor that item 198 shows is irrelevant. It does so under either of two
within-core criteria, and each criterion uses only the action's own quadratic operator or its symmetry. The
action alone cannot select a tuple. On the Lorentzian section both criteria give eta, and the selection fails
both as a minimum and as a critical point.

1. (i) Routes (a) and (c) merge. About every configuration, the second variation of eq:Smatrix (C = 0, no matter)
   carries the contraction form w of the matrix indices in three places: the outer weights, the Laplacian
   weights and the ghost weights. Its middle term is exactly -(1/2g^2)||G_w(a)||^2, with
   G_h(a) = h_{mu nu}[Y^mu, a^nu].
   - A background gauge term (1/2 xi g^2)||G_h||^2 about a Darboux tuple cancels the middle term for every a
     iff h = +-sqrt(xi) w.
   - The S_h critical condition is G_h(X-Y) = 0. So the only weights whose gauge function makes the
     gauge-fixed quadratic operator about the selected tuple a Laplacian on each component (minimal or
     Laplace type) are the nonzero multiples of w. On the Euclidean section the positive ones are positive
     definite and, by item 198's scale invariance, select one tuple.
2. (ii) Covariance. S_h[RY;RX] = S_{R^T h R}[Y;X].
   - Take a configuration-independent h. Item 198's first-order criterion (K' proportional to K iff h'
     proportional to h) shows that the selection commutes with the identity component of O(w) iff h is
     invariant, so h = lambda delta (SO(4)) or lambda eta (SO(3,1)).
   - Configuration-dependent covariant forms exist, e.g. h = theta_0^T theta_0. For |theta_1| != |theta_2| the
     stabiliser SO(2)xSO(2) leaves a ratio a/b free. For |theta_1| = |theta_2| the stabiliser is U(2) and h is
     a multiple of delta. This is a bounded gap and is recorded as such.
3. (iii) Route (b) is a bounded no-go.
   - S depends on a configuration only through its commutators, so it is constant on the Darboux tuples with a
     given theta_0.
   - Darboux tuples are stationary, so the gauge directions lie in ker S_2. Hence
     S_2^Y(X-Y) = eps^2 S_2^x(theta_0 A) + O(eps^3), independent of the orbit coordinate G at the order at which
     S_h selects.
   - A selection from the action therefore needs a non-gauge-invariant term. The gauge term of (i) is one such
     term. This is the scout's warning, made exact.
4. (iv) Lorentzian (the trap in route c).
   - With w = eta, both criteria give eta, and K = theta_0^T eta theta_0 has the signature (1,3).
   - Beyond the unboundedness that item 196 already records, the first-order critical equation forces
     widehat{d_beta G} = k_beta (kKA^)/(kKk) off the cone. That is not square integrable whenever kKA^ is
     nonzero on the cone. Example: A = delta_{alpha 0} times a Gaussian, for every theta_0.
   - So no critical Darboux tuple exists in the HS class. The selection fails as a critical point, not only as a
     minimum.

This does not derive the selection principle (selection by S_h) or either criterion from the matrix integral.
Those remain inputs, as does the Euclidean section. The single free weight (a positive-definite form modulo
scale, 9 parameters) is reduced to none, conditional on one of two action-built criteria.

## Target and status

- **Problem A.** OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Source: the appH Problem A ledger entry and
  Missing step at L2302ff. The ch17 A passage is unchanged by this package, which proposes no label change.
- **Original target.** An error-controlled identification of the algebraic inclusion generated by the matrix
  data with the diamond algebra, i.e. the dictionary assumption derived.
- **Edge.** `A.selection-H3-weight-free-from-action-quadratic-operator`. Source: frontier.yaml L1743, review-284-r2
  open avenue 1.
- **Dependencies.**
  - Darboux-tuple paragraph (item 196): appH L2190-2263.
  - Weights paragraph (item 198): L2265-2300.
  - S_2 / gauge term / ghost operator: L1325-1334.
  - eq:Smatrix: ch03 L143.
  - def:matrix-coords-ext: eta contracts matrix indices only.
  - ass:lorentzian: ch04 L328.
- **Classification of this package.** PROGRAMME-CONDITIONAL, a sub-lemma of the selection step. It removes the
  free weight given stated criteria and does not close A.

## Source reading

Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT. The appH sha1 was
4229cd7b8fd9b746a8eed2227b22d63335d5c71e / 1600277 B, matching the dispatch pin.

Read in full:
- appH L1300-1399: rank-4 quadratic fluctuations, S_2, gauge term, ghost, symmetry class.
- appH L2186-2303: Darboux-tuple paragraph, weights paragraph, start of the Missing step.
- appH L144-150: rank-4 point, w_k, O(3,1) of the matrix index.
- ch03 L95-200: def:matrix-coords, eq:Smatrix, def:matrix-coords-ext.
- ch04 L320-340: ass:lorentzian.
- frontier.yaml edge L1743-1765.
- sme-scout-20261226-1600 L24-62: A-1 constraints, Gribov, Lorentzian, A-2, A-4.
- review-284-r2 Scope and avenues.
- The 284 generator, used as a template.

`label_index.py` was run on eq:Smatrix and ass:lorentzian. The payload adds one \eqref: eq:Smatrix, which is
defined in ch03 L143. The kit label guard passed.

## Research and reasoning

Conventions follow the weights paragraph: theta_0 is nondegenerate, K = theta_0^T h theta_0, and
-Delta_K = h ad ad. Constant-block Fourier symbol: [x^mu, .] -> (theta_0 k)^mu, up to a factor i.

**(i) The kinetic and gauge weights.**
- S(X) = -(1/4g^2) w_m w_n Tr([X_m,X_n]^2). Its t^2 coefficient at X + t a equals
  (1/2g^2) sum_k w_k Tr(a_k (Da)_k), with D as at L1330. Verified numerically on random 6x6 Hermitian matrices for
  w = delta and w = eta (V1). The tooth: wrong outer weights fail.
- Middle term: sum_k w_k Tr(a_k(-sum_l w_l[X_k,[X_l,a_l]])) = Tr(G_w G_w) = -||G_w||^2, because G_w is
  anti-Hermitian (V2).
- Cancellation, "only if": on the constant block, ||G_h(a)||^2 = integral of |v_h . a^|^2 with v_h = h theta_0 k.
  - Equality of the forms ||G_h||^2 and xi ||G_w||^2 on all Hermitian square-integrable a gives
    v_h v_h^T = xi v_w v_w^T almost everywhere. Localise a^ near +-k0; the symbols are even in k.
  - So h theta_0 k is parallel to w theta_0 k for all k. Since theta_0 is onto, every vector is an eigenvector of
    w^{-1} h, so h = c w with c^2 = xi.
  - The reduction from a general Darboux tuple uses Ad_U covariance: G_h about UxU* of UaU* is U G_h(a) U*.
  - Checks: sympy solves the parallelism polynomial system symbolically in all 10 entries of h and returns
    h = lambda w (V3). The finite-matrix teeth (V2) show an a-dependent ratio for h != c w and the constant
    ratio c^2 for h = 2.5 w.
- After cancellation the third term of D, -2[[Y_l,Y_k],a_l], vanishes because Darboux commutators are central.
  The gauge-fixed operator is therefore sum_l w_l ad_l^2 on each component.

**(ii) Covariance.**
- S_h[RY;RX] = S_{R^T h R}[Y;X] is immediate (V5, with a tooth).
- Covariance of the first-order selection for all A at fixed theta_0 requires P_K = P_{K'}, with
  K' = theta_0^T R^T h R theta_0. By weights-paragraph L2284 this holds iff K' is proportional to K, which holds
  iff R^T h R is proportional to h.
- det gives c^4 = 1, and continuity of c(R) on the connected identity component (c(1) = 1) gives c = 1.
- Lie-algebra nullspace (sympy, V4): so(4) has invariant symmetric forms span(delta), dimension 1, and so(3,1)
  has span(eta), dimension 1.
- Stabiliser of theta_0 = (theta_1, theta_2) blocks inside so(4):
  - (1,2): dim 2, with invariant forms of dim 2;
  - (1,1): dim 4, with invariant forms of dim 1;
  - (1,-1): dim 4, with invariant forms of dim 1.
- theta_0^T theta_0 is equivariant (random R in SO(4)). Tooth: its P_K differs from the P_K of delta when
  |theta_1| != |theta_2|.

**(iii) The action alone (route b).**
- The quartic action is a function of commutators only. All Darboux tuples with theta_0 have commutators
  i theta_0, so S is constant (formally infinite, proportional to Tr 1) on them.
- Identity (D[X,u])_k = [sum_l w_l [X_l,[X_l,X_k]], u] for every X (V6, generic X). At a stationary X it
  vanishes. Darboux tuples are stationary because [x_l,[x_l,x_k]] = [x_l, i theta_0] = 0.
- D is symmetric for the w-weighted trace form (V6). So S_2^x(a + gauge) = S_2^x(a). V6 checks this at a
  commuting, hence stationary, configuration and in the constant-block symbol Q(a) = (p.wp)(a.wa) - (p.wa)^2.
  Tooth: at a non-stationary X, S_2 changes along gauge directions.
- Expansion: S_2^Y(X-Y) = S_2^x(U*XU - x), and U*XU - x = eps theta_0 A + i[x, eps G] + O(eps^2). The middle
  piece is a gauge direction in ker S_2^x, and the cross terms are O(eps^3). Therefore
  S_2^Y(X-Y) = eps^2 S_2^x(theta_0 A) + O(eps^3).

**(iv) Lorentzian.**
- K = theta_0^T eta theta_0 has eigenvalues (-1, 1, 4, 4) for theta = (1,2) (V7). Sylvester's law gives the
  signature (1,3) in general.
- The critical equation Delta_K G = d_alpha(K^{alpha beta} A_beta) becomes, in Fourier variables,
  -(kKk) G^ = i (kKA^). So widehat{d G} = k (kKA^)/(kKk) off the cone.
- Near a regular cone point (k != 0, gradient 2Kk != 0), |kKk| is comparable to the distance to the cone, so
  |.|^2 is not locally integrable if kKA^ != 0 there.
- For A^ = e_0 phi, kKA^ = (Kk)_0 phi. The hyperplane (Kk)_0 = 0 cannot contain the nondegenerate cone, so
  kKA^ is nonzero on part of the cone.
- Any HS-class critical tuple (d G in L^2) would agree with this formula almost everywhere, which is a
  contradiction.
- Monte Carlo (V7, 4e6 Gaussian-importance samples) confirms that the norm restricted to |kKk| > d grows like
  1/d: ratios 1.86, 1.91, 1.94 as d halves. The Euclidean control converges: ratios 1.007, 1.002, 1.0006.

**Literature.** No new citation is used. The scout's Lorentzian pointer (arXiv:2501.17798, abstract-level per
the scout) is not used in the text and is not independently verified here. The background-field facts used are
the standard gauge-fixing identities, which are re-derived above.

**Comparison with the target.** The edge asked for a weight-free selection built from the action's quadratic
operator. Delivered:
- a weight-free selection on the Euclidean section, at first order, given the minimal-operator criterion or
  covariance with a configuration-independent form;
- an exact proof that the action itself carries no selection (iii);
- an exact Lorentzian nonexistence result (iv).

The selection principle itself is still an input.

## Claim classification

| Claim | Class |
|---|---|
| S_2 carries w as outer/Laplacian/ghost weights; middle term = -(1/2g^2)\|\|G_w\|\|^2 | established identity |
| Gauge term cancels middle term iff h = +-sqrt(xi) w (about Darboux tuples) | established (exact, Fourier + Ad_U) |
| Weights making the gauge-fixed operator Laplace-type are the nonzero multiples of w; positive ones select one tuple on the Euclidean section | established, given the criterion |
| Using that criterion (or covariance) to fix the selection's h | input (criterion) |
| Configuration-independent covariant h is lambda delta / lambda eta | established (first order for "only if"; exact classification) |
| theta_0-dependent covariant h not fixed when \|theta_1\| != \|theta_2\| | established (bounded gap) |
| S constant on Darboux tuples; S_2^Y(X-Y) independent of G to O(eps^2) | established (exact / second order) |
| Lorentzian: no first-order critical tuple in the HS class for generic A | established (first order) |
| Selection by S_h; Euclidean section | input |
| Identification with the diamond algebra; dictionary assumption | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`.

**Insertion point:** directly before the unique anchor
`\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated`. This
anchor occurs once; it is PRE line 2302. The bytes immediately before it are the weights paragraph's closer,
`symbols outside the stated class, and close nothing in Problem~A.\r\n\r\n` (asserted by the generator).

**Text affected:** nothing is replaced or removed. The new paragraph is placed after the weights paragraph and
before the Missing step.

The payload (LF source `payload_src_r2.tex` shown; integrate `payload_r2.crlf.tex`) is:

```latex
\paragraph{The weights of the Darboux-tuple selection from the action (derivation within the class; not closure).}
Keep the notation of the two preceding paragraphs, take Equation~\eqref{eq:Smatrix} with \(C_{\mu\nu\lambda}=0\) and no matter term, and let \(w=\operatorname{diag}(w_0,\dots,w_3)\) be the constant form that contracts its matrix indices, \(\eta\) there and \(\delta\) on the Euclidean section.
For symmetric \(h\) and fluctuations \(\mathsf a\) about a tuple \(Y\) put \(G_h(\mathsf a)=h_{\mu\nu}[Y^\mu,\mathsf a^\nu]\), and write \(S_h[Y;X]\) for \(S_h[Y]\) at the coordinate matrices \(X\).

(i) \emph{Weights of the quadratic operator.} About every configuration the second variation of the action is \(S_2\) of the paragraph on quadratic fluctuations of the rank-\(4\) point, with the \(w_k\) of this form: its components are contracted with \(w\), its Laplacian \(\sum_lw_l\,\mathrm{ad}_l^2\) and its ghost operator carry the weights \(w\), and its middle term is \(-\frac{1}{2g_{\mathrm{YM}}^2}\|G_w(\mathsf a)\|_{\mathrm{HS}}^2\).
The form \(w\) does not depend on the configuration, and on the Euclidean section it is positive definite.
For \(\xi>0\) the background gauge term \(\frac{1}{2\xi g_{\mathrm{YM}}^2}\|G_h(\mathsf a)\|_{\mathrm{HS}}^2\) about a Darboux tuple cancels the middle term for every \(\mathsf a\) if and only if \(h=\pm\sqrt\xi\,w\).
By (i) of the Darboux-tuple paragraph it suffices to take the constant block, where in Fourier variables the condition reads
\[
  (h\theta_0k)(h\theta_0k)^{\mathrm T}=\xi\,(w\theta_0k)(w\theta_0k)^{\mathrm T}\qquad\text{for all }k,
\]
so that every vector is an eigenvector of \(w^{-1}h\).
The critical condition of \(S_h\) is \(G_h(X-Y)=0\) about \(Y\), and the commutators of a Darboux tuple are central, so the weights \(h\) whose gauge function \(G_h\), used in a background gauge term about the selected tuple, makes the gauge-fixed quadratic operator of the action the Laplacian \(\sum_lw_l\,\mathrm{ad}_l^2\) on each component for some \(\xi>0\) are the nonzero multiples of \(w\); on the Euclidean section the positive ones are positive definite and, by the scale invariance of the preceding paragraph, select one tuple.

(ii) \emph{Covariance.} The action is invariant under \(X^\mu\mapsto R^\mu{}_\nu X^\nu\) for \(R^{\mathrm T}wR=w\), and \(S_h[RY;RX]=S_{R^{\mathrm T}hR}[Y;X]\), so that \(Y_h[RX]=R\,Y_{R^{\mathrm T}hR}[X]\) where the minimisers are unique.
For a form \(h\) that does not depend on the configuration, the selection commutes at first order, for every \(A\), with every \(R\) in the identity component of the group of \(w\) if and only if \(R^{\mathrm T}hR\) is a multiple of \(h\) for all such \(R\), by the preceding paragraph, since \(\theta_0\) is nondegenerate.
The determinant and the connectedness of the identity component make the factor \(1\), and the invariant symmetric forms of \(\mathrm{SO}(4)\) and of \(\mathrm{SO}(3,1)\) on \(\mathbb R^4\) are the multiples of \(\delta\) and of \(\eta\).
On the Euclidean section this leaves \(h=\lambda\delta\) with \(\lambda>0\), which gives the tuple of (i), unique at first order and with no free weight.
For forms that depend on the configuration covariance is weaker: \(h=\theta_0^{\mathrm T}\theta_0\) is positive definite and covariant, and it is a multiple of \(\delta\) only if \(\theta_0^{\mathrm T}\theta_0\) is a multiple of the identity.
In an orthonormal basis with \(\theta_0^{01}=\theta_1\) and \(\theta_0^{23}=\theta_2\), the stabiliser of \(\theta_0\) in \(\mathrm{SO}(4)\) is \(\mathrm{SO}(2)\times\mathrm{SO}(2)\) if \(|\theta_1|\neq|\theta_2|\), with invariant forms \(a\delta\) on the indices \(0,1\) plus \(b\delta\) on \(2,3\), and a group \(\mathrm U(2)\) if \(|\theta_1|=|\theta_2|\), with invariant forms the multiples of \(\delta\).
So covariance alone fixes a form that depends on \(\theta_0\), up to a factor, only when \(|\theta_1|=|\theta_2|\).

(iii) \emph{The action alone.} The action depends on a configuration only through its commutators, which equal \(\mathrm i\theta_0\) for every Darboux tuple with this \(\theta_0\), so it takes the same, formally infinite, value on these tuples and selects none.
A Darboux tuple \(x\) is stationary, its commutators being central, so \((\mathsf D[x,\mathsf u])_k=[\sum_lw_l[x_l,[x_l,x_k]],\mathsf u]=0\) and the gauge directions lie in the kernel of the symmetric form \(S_2\) about \(x\).
With \(\epsilon A\) and \(\epsilon G\) in place of \(A\) and \(G\), \(Y=e^{\mathrm iG}xe^{-\mathrm iG}\) and \(S_2^Y\) the quadratic action about \(Y\), unitary invariance of the trace then gives
\[
  S_2^Y(X-Y)=\epsilon^2\,S_2^x(\theta_0A)+O(\epsilon^3),\qquad(\theta_0A)^\mu=\theta_0^{\mu\alpha}A_\alpha ,
\]
so the quadratic action of \(X-Y\) about \(Y\) does not depend on \(G\) at the order at which \(S_h\) selects \(Y\).
A selection built from the action therefore needs a term that is not gauge invariant, such as the gauge term of (i).

(iv) \emph{Lorentzian form.} For \(w=\eta\), (i) and (ii) give multiples of \(\eta\), and \(K=\theta_0^{\mathrm T}\eta\theta_0\) has the signature of \(\eta\).
Besides the unboundedness of \(S_\eta\), at first order the critical condition \(\Delta_KG=\partial_\alpha(K^{\alpha\beta}A_\beta)\) forces, off the cone \(k_\rho K^{\rho\sigma}k_\sigma=0\),
\[
  \widehat{\partial_\beta G}=\frac{k_\beta\,k_\alpha K^{\alpha\gamma}\hat A_\gamma}{k_\rho K^{\rho\sigma}k_\sigma},
\]
which is not square integrable when \(k_\alpha K^{\alpha\gamma}\hat A_\gamma\) is continuous and nonzero at a point of the cone other than \(0\), as for \(A_\alpha=\delta_{\alpha0}e^{-|x|^2/2}\) and every \(\theta_0\).
For such \(A\) no Darboux tuple \(e^{\mathrm iG}xe^{-\mathrm iG}\) with square-integrable \(\partial G\) is critical at first order, so the selection fails as a critical point and not only as a minimum.

These are an exact second-variation identity and an exact criterion for the gauge weights in (i), an exact covariance identity with first-order statements and exact classifications of invariant forms in (ii), an exact constancy statement and a statement to second order in \(\epsilon\) in (iii), and a first-order nonexistence statement in (iv), with finite-matrix, exact symbolic and Monte Carlo computations.
On the Euclidean section and at first order the action fixes the weight of the selection as \(\delta\), up to the irrelevant factor, once the gauge function of the selection is required to make the gauge-fixed quadratic operator about the selected tuple a Laplacian, or the selection to be covariant with a form that does not depend on the configuration; the selection by \(S_h\) and these requirements are inputs.
They do not derive the selection or these requirements from the matrix theory or its integral, give a selection on the Lorentzian section, exclude forms that depend on the configuration when \(|\theta_1|\neq|\theta_2|\), treat orders beyond the first, the cubic term or a matter term, decide whether replica traces or entropies of the cut depend on \(h\), and close nothing in Problem~A.
```

**Stale passages elsewhere.** Two sentences remain true as written: weights-paragraph L2300 ("They do not fix h
from the matrix theory or its integral") and Darboux paragraph L2262 ("The positive-definite form h and the
selection by S_h are inputs"). The new paragraph fixes h only given stated criteria, which it calls inputs. No
replacement is proposed.

## Verification scripts

- `proposals/286-a-weight-free-selection/verify_286.py` (sha1 f79ba33a...): checks V1-V7 as described above, 44
  checks, with teeth in V1, V2, V4, V5 and V6.
  - Parameter coverage: both w = delta and w = eta in V1, V2, V3, V4 and V6.
  - Three theta_0 classes: |theta_1| != |theta_2|, theta_1 = theta_2 and theta_1 = -theta_2.
  - Generic versus stationary backgrounds.
  - Lorentzian against a Euclidean control.
- `proposals/286-a-weight-free-selection/make_payload_r2.py` (sha1 c2361d0e599c6c917c80cf3e36198e59894dd667):
  - pins PRE (appH) and `review-r1.md` (sha1 96fbfa8d...) and `payload_src_r1.tex` (sha1 d0da313b...);
  - asserts each gatekeeper snippet (M1, m1) verbatim, once, in the review;
  - applies each exactly once (kit `replace_once`) and asserts the r2 source differs from r1 only by them,
    then writes `payload_src_r2.tex` (sha1 50ddebe3d3d23ac7daaff0ff1dbea244bf7080f7);
  - keeps every r1 guard and control: anchor uniqueness and adjacency, the kit guards with 23 positive
    controls, backslash-survival plus control, the 7-token escape count, label-vocabulary plus control;
  - splices, checks POST by slicing, and writes `payload_r2.crlf.tex` and
    `appH-microscopic-proofs-spliced-r2.tex`. Output: `make_payload_r2.out`.
- `cert-r2.log`: out-of-repo certificate for the r2 spliced copy.
- `verify_286.py` is unchanged (sha1 f79ba33aa357438e268a09a8043128399631cbcb). The mathematics is unchanged by
  M1/m1. Re-run in r2: 44/44 PASS, output byte-identical to `verify_286.out`.

**Reproduction pack** (run from the repository root):

```
python proposals/286-a-weight-free-selection/verify_286.py
  expect: SUMMARY: 44/44 PASS (output identical to verify_286.out)
          V3 delta/eta: solution diag (1,1,1,1) / (-1,1,1,1) times lambda
          V4 stabiliser dims: (1,2)->stab 2, forms 2; (1,1)->4,1; (1,-1)->4,1
          V7 K eigenvalues [-1. 1. 4. 4.]; Lorentzian ratios ~1.86,1.91,1.94 (>1.6); Euclidean <1.02
python proposals/286-a-weight-free-selection/make_payload_r2.py
  expect: review-r1 snippet M1 / m1 present verbatim (once); applied M1 / m1 exactly once;
          r2 source differs from r1 only by M1 and m1
          payload guards: CLEAN ; 25 x CTRL-FIRED, 0 DEAD ; backslash-survival: CLEAN ; label-vocabulary: CLEAN
          PRE   sha1 4229cd7b8fd9b746a8eed2227b22d63335d5c71e  1600277 B
          INS   sha1 3fee575fa24622978cc907e013ceb455a1e6f7b1  7124 B  CRLF=43
          POST  sha1 3aa45e0ba8ae645d9308567a0eee02d87d2afe94  1607401 B
          anchor PRE line 2302, POST line 2345 ; payload POST lines 2302-2344 ; POST slice check: OK
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/286-a-weight-free-selection/appH-microscopic-proofs-spliced-r2.tex
  expect: 3aa45e0b... (1607401 B); rc=[0,0,0,0]; undefined citations 0, undefined references 0;
          multiply defined 0; bibtex Warning 0; Overfull hbox total 0, >2.0pt 0, max 0.000pt; 653 pages;
          diff --check rc=0, control FIRED; scratch trees removed; CERT PASS
```

INS grows by 121 B over r1 (M1 +74 B, m1 +47 B). The CRLF count is unchanged (43), since both edits are within
lines.

The Monte Carlo seed is fixed (2860), so the V7 ratios reproduce exactly.

## Decisions Taken

- **Route.** Routes (a) and (c) are pursued as one, because they coincide: the kinetic form of S_2 is the
  contraction form. (a) is made precise as the minimal-operator criterion. Route (b) was carried out and gives a
  bounded no-go (iii), so it is not offered as a selection.
- **What counts as "from the action".** Two criteria are stated as inputs: minimal operator, and covariance with
  a configuration-independent form. Neither is claimed to be derived from the matrix integral. This follows the
  scout's warning that background-field gauge fixing fixes the kinetic form, not the gauge weights. Rejected:
  claiming h = delta as derived outright, which would be an overclaim.
- **The theta_0-dependent covariant forms are kept as an explicit gap** rather than excluded by fiat.
- **Lorentzian.** Item 196's "fails as a minimum" is sharpened to "fails as a critical point in the HS class",
  because the scout's A-4 suggested that a stationarity-only selection might survive. It does not survive at
  first order for generic A.
- **Placement.** The new paragraph goes after the weights paragraph, with no edit to existing text.
- **r2.** The gatekeeper snippets are applied verbatim, and nothing else is changed. Both were checked and found
  correct (see Response to review-r1). The optional m2 and m3 are left unchanged, as the review permits, to keep
  the accepted text otherwise identical.

## Milestone assessment

Routine. This is a conditional sub-lemma that removes a free datum given stated criteria. It derives no
critical-path step.

## Status-label recommendation

The current critical-path set at full-GR scope is A, B, C, D1, E, F, G-derived and N (ch17 criterion; appH
ledger), unchanged. Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.

## Author decision needed

None.

## Remaining open step

To make the cut a derived datum:
1. Derive a selection principle from the matrix integral: the selection by S_h, or a slice fixed by the measure,
   e.g. via the Faddeev-Popov structure of the Gaussian integral about X. This step is still an input.
2. Remove the theta_0-dependent covariant alternatives for |theta_1| != |theta_2|. One route is to show that the
   minimal-operator criterion is forced. Another is a uniformity requirement in theta_0.
3. Prove existence and uniqueness beyond first order (scout A-2, Moser/SW; Gribov).
4. On the Lorentzian section, find a selection that is not a minimum or a critical point of S_eta in the HS
   class. Candidates are a Euclidean-defined cut continued in theta_0 or in the index form, and an i-epsilon
   prescription. This is gated on E per review-284-r2 H6.
5. Then establish H1: entropy- or replica-level h-independence, gated on B.
6. Finally, make the identification with the diamond algebra (the Missing step).

**Ranked open avenues** (derivation-first):
1. Selection principle from the FP structure of the integral about X.
2. Exclusion of theta_0-dependent forms.
3. Lorentzian continuation of the Euclidean cut (E-gated).
4. Existence beyond first order.

## Special instructions for the gatekeeper

- Do not let the paragraph be read as deriving h from the matrix integral. The two criteria and the selection by
  S_h are inputs, as the closer says.
- Re-check the "only if" of (i): the Hermitian restriction on a, and the localisation at +-k.
- Re-check that (ii) uses item 198's criterion in the right direction: the selections coincide for all A only if
  K' is proportional to K.
- Re-check (iii)'s O(eps^3) bookkeeping: U*XU - x = eps theta_0 A + i[x, eps G] + O(eps^2).
- Re-check (iv): local non-integrability of 1/dist^2 at regular cone points, and that the cone is not contained
  in (Kk)_0 = 0.
- Run off-default values: change theta_0 blocks in V4/V7, and the seeds.
- r2: confirm the payload differs from r1 only by the two review snippets (the generator asserts this). The
  integrator splices `payload_r2.crlf.tex` (INS 3fee575f... / 7124 B) before the unique Missing-step anchor,
  giving POST 3aa45e0b... / 1607401 B on PRE 4229cd7b... / 1600277 B.
