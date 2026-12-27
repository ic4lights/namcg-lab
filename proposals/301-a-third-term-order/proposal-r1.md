# Proposal 301-a-third-term-order, round 1

Proposed ordinal 215. Problem A, route (b). This is avenue 1 of review 300-r2 (Scope): the order in `L_UV` of the third term, computed with the deformed-cut invariant algebra.

## Result

**First-line claim.** At first order, for one mode with `b_2 = 0`, the matrix Gauss operator factorises exactly as `D_eps = (1 + eps*Y) d`, with `Y v = s a_S (b . A_b v)`, where `A_b` is the symmetric segment average along `b`. This holds because `q.b = 0` makes `s = sin(q.y)` constant along `b`. The leading part `Y_0 v = 2 s a_S (b.v)` is a component-mixing multiplication. It equals, to first order, the change from item 214's variable `A` (formed with the constant-block `omega_0`) to the variable of B's Gauss-charge paragraph formed with the bivector of `X`, pulled back to `y`.

Consequences:

- **In B's variable `A~ = (1 - eps*Y_0) A`, the third term is absent.** The Gauss law is flat to `O(eps |b|^3)` for every mode with `b_2 = 0`, magnetic modes included. With the deformed cut taken directly (allowed by 214 (i)), the first-order change of the invariant-algebra entropy is just the state term plus the cut term. No intertwiner is needed. This holds at Poisson order (leading order in `|b|`), and only under differentiability.
- **In 214's variable `A`, with the state held fixed and the L2 reference, the third term is of order `L_UV^2`.** The identity below is exact, and the lattice computations are tier-3:
  - The third term equals the state change of `omega_0 o beta_eps` at the flat Gauss law, minus the change of the L2 reference (a Gram Jacobian).
  - Its frozen-plane density is `alpha eps (tr Y - 3 n.Y n) = 2 alpha eps s (a_S.b - 3 (a_S.n)(b.n))`, with `Y = sym(Y_0)`.
  - On a lattice, `alpha ≈ 0.0073` and `0.0084` per lattice spacing squared in two discretisations.
- **So the third term found in 214 (iv) is a relabelling.** It moves into the state term and into the reference of the classical term. It is not an additional area term.

**Classification:** PROGRAMME-CONDITIONAL. No label change.

## Target and status

- **Problem A** (`sec:status-A`), as recorded in the problem-ledger appendix: OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. This snapshot is unchanged by this package. Chapter 17 (`sec:ch17-done`) puts A in the critical-path set of the full-GR / matrix-derived scope.
- **Original target.** Route (a) or (b) of the Missing step, read in full at appH L3018-3048 (PRE):
  - (a) derive Assumption `ass:dictionary` from the matrix model; or
  - (b) re-derive the other critical-path chains without it.

  Route (b) has two sub-problems: the Presentation-A algebra on nonconstant backgrounds, with its slice, momenta, state and centre; and the identification with `H_D`.
- **This package** belongs to the first sub-problem of route (b), the centre on nonconstant backgrounds. It also touches B's edge sector. Upstream gating: the area-order bookkeeping uses B's edge rule (OPEN / CRITICAL PATH, PROGRAMME CONDITIONAL).
- **Dependencies:** items 209-214, B's Gauss-charge / edge-sector paragraph (`Order L_UV^2: locality of the coupling ...`, appH L6222 PRE), and B's edge-integral paragraph (L6249).
- No discrepancy was found between the ledger and Chapter 17 for A in the passages I read.

## Source reading

- **Mode:** digest plus targeted reads. `make_digest.py --check` printed DIGEST CURRENT, but per memory this is vacuous on a dirty tree. I therefore re-hashed appH: PRE `a217fd3e3768aa8c92cfea892fd32d8f7759d426`, 1716987 B, which matches the pin.
- **Read in full:**
  - items 209-214 (appH L2655-3017 PRE);
  - A's Missing step (L3018-3048);
  - B's locality / Gauss-charge / edge-sector paragraph (L6222-6247);
  - B's edge-integral paragraph (L6249-6257);
  - B's gauge-sector remark (L3717-3722);
  - review `300-r2` (Scope);
  - scout `20261227-2000` R1.
- **Labels:** `label_index.py` confirmed `ass:emergent-op` and `sec:status-B`.
- This is not a full scan. No definition, assumption, scope or status passage is changed.

## Research and reasoning

### (i) Exact factorisation of the Gauss operator

- **Setting:** item 214's notation, one mode with `q_1 = 0` (so `b_2 = 0`) and `b = theta_0 q / 2`. Then `q.b = 0` (`theta_0` is antisymmetric). It follows that `s(y + t b) = sin(q.y + t q.b) = s(y)`, and likewise for `c`.
- **The shift difference.** Hence `Xi_s lam(y) = s(y) lam(y+b) - s(y-b) lam(y-b) = s(y)(lam(y+b) - lam(y-b))`. By the fundamental theorem of calculus on the segment, `lam(y+b) - lam(y-b) = int_{-1}^{1} b.grad lam(y+tb) dt = b . A_b grad lam`.
- **Factorisation.** So `a_S Xi_s lam = Y grad lam`, with `Y v = s a_S (b . A_b v)`. This gives `D_eps = grad + eps a_S Xi_s = (1 + eps Y) grad`. It is exact as an operator identity at first order in `eps`, with no expansion in `|b|`. [S1, S2]
- **The pulled-back constraint of 214 (iv).** Using `[grad, Xi_h] = Xi_{grad h}` and `r = grad h + a_S s`:

  `grad lam + eps Xi_r lam = (1 + eps(Y - Xi_h)) grad(lam + eps Xi_h lam) + O(eps^2)`. [S3]

  So the tilt `1_R Xi_r psi` has two parts: `-Xi_h`, which is the pull-back of the cut (it comes from writing the cut change as `alpha_eps`), and `Y`.
- **Expansion in `|b|`.** `A_b = 2 + (b.d)^2/3 + (b.d)^4/60 + ...` [S4]. Hence `Y = Y_0 + O(|b|^3)` on smooth functions, with `Y_0 = 2 s a_S b^T`. This is a pointwise matrix acting on the three components. It mixes them along `a_S`, and as a multiplication operator it commutes with `1_R(J)` for every `R`.

### (ii) The variable

- **Poisson order.** At Poisson order, `delta a^mu = i[X^mu, lam]_* = -{X^mu, lam} = -(dX) theta_0 grad lam`, with `dX = 1 - eps s zeta q^T`. With 214's variable `A = omega_0 a` (up to the sign fixed by 214's convention `delta A = +D_eps lam`), this gives `omega_0 (dX) theta_0 = 1 + eps Y_0`. [S5, exact rational arithmetic for a random invertible antisymmetric `theta_0`]
- **B's variable.** The variable with a flat Gauss law is `A~ = (1 - eps Y_0) A`. It equals `(dX)^T omega_X a`, with `omega_X = ((dX) theta_0 (dX)^T)^{-1}` [S5]. That is the pull-back to `y` of `a^mu omega_{mu nu}`, formed with the Poisson bivector of the coordinates `X^mu`.
- **This is B's variable** in the Gauss-charge paragraph: "on `A_nu = a^mu omega_{mu nu}` as `delta A = -d lam`, for every Poisson bivector". Item 214 instead formed `A` with the constant-block `omega_0` ("the map from `a` to `A` is constant").
- **Restriction to `Pi`.** Because `b_2 = 0`, the `Pi` components of `Y_0 v` involve only `Pi` components of `v`. So the restriction to the three components along `Pi` is consistent.
- **The map is a local symplectic automorphism.** `beta_eps: (A, E) -> (A~, (1 + eps Y_0^T) E)` is symplectic. As a multiplication it preserves `range 1_R(J)` (for fields and momenta) for every `R`. It also preserves the deformed cut `O_eps V_0` of 212 (ii) to first order, because `N O_eps V_0 = O_eps N V_0 + O(eps^2) = O_eps V_0 + O(eps^2)`.
- **The centre.** At `1_R(J)`, the flat centre in `A~` is generated by the normal flux of `E~`. In `E` it is the flux along `n~ = (1 + eps Y_0) n = n + 2 eps s (b.n) a_S` [S6]. So the tilt of the centre at the fixed cut found in 214 (iv) is this relabelling.
- **No conflict with 214 (iii).** The magnetic no-go there concerns generators acting in the same way on each component, with commutator `T_w`. `Y_0` mixes components, and it is not antisymmetric, so it is not an orthogonal generator. The Coulomb intertwiner of 214 (iii) is not needed.

### (iii) The third term

- **Chain rule in `A~`.** Take the deformed cut `V_eps` directly; 214 (i) gives the invariant subalgebra and centre for any closed `V`. In `A~` the constraint is independent of `eps` at the order of `Y_0`. If `S(omega_eps | V_eps)` is differentiable, the chain rule then gives total = state term + cut term. There is no third term.
- **The identity in `A`.** In 214's variable, with the state held fixed, `inv(V_0, (1 + eps Y_0) d) = beta_eps(inv(V_0, d))`. Hence, exactly:

  `S_L2(omega_0 | inv(V_0, G_eps)) = S_L2(omega_0 o beta_eps | inv(V_0, G_0)) - (1/2) ln det Gram((1 + eps Y_0) u_k)`,

  with `u_k` an L2-orthonormal basis of the flat centre. The conditional part is equal on both sides. [L3: matches to ~1e-9 at N=40, 80 for a random nonsymmetric `Y`]
- **Teeth for L3.** The identity fails without the Jacobian, which is volume-extensive (`-8.94` at N=40 and `-17.87` at N=80). It also fails for a non-symplectic dressing.

### (iv) Order of the third term in `A` (frozen plane, lattice, tier 3)

- **Symmetry reduction.** The frozen model has a constant `Y_0`, the tangent half-space and the componentwise vacuum (the Feynman-type vacuum of 211 (i) and 214). By rotations about `n` and reflections, the area density is linear: `L(Y_0) = alpha tr Y + beta n.Y n`. Two conditions fix it:
  - `L(1) = 0`, because `(1 + eps) d` has the same range as `d`, so the same algebra and the same L2 reference;
  - antisymmetric `Y_0` gives zero, because a constant rotation of the components leaves the componentwise vacuum and the L2 reference invariant and preserves the cut.

  Hence `L = alpha (tr Y - 3 n.Y n)`. [L1, L4: `Y = 1` gives zero to 4e-10; antisymmetric gives zero in the variant where the map preserves the cut and is nonzero, as a tooth, where it does not; `L(tt) = -L(nn)` per `k`; the off-diagonal part is odd in `k`, so its angular mean is 0]
- **Lattice computation.** A periodic chain normal to `dR`, continuous tangential momentum `k`, two cuts. Entropy = classical part (L2-orthonormal reference on the centre) + conditional part (Schur complement, symplectic eigenvalues).
  - The third term per `k` is edge-localised: it is independent of the size N [L2].
  - It decays as `k^-4` at large `k` and is bounded as `k -> 0`.
  - The integral `(1/2pi) int k dk` per edge gives `alpha = 0.0073` (variant 1: both components on sites) and `0.0084` (variant 2: the normal component excluded at the straddling site), per lattice spacing squared.
  - In both variants the classical part dominates. The conditional part is `+0.0011` and `-0.0021` for `L(nn)`, so its sign depends on the regulator.
  - These values come from the verify run at 30 log-spaced `k`. An earlier probe at 36 points gave the same four digits.
- **In the mode variables:** `Y = s (a_S b^T + b a_S^T)` gives `2 alpha eps s (a_S.b - 3 (a_S.n)(b.n))`, of order `L_UV^2` with `Lambda ~ 1/(lattice spacing)`.
- **Scope of the lattice result.** This is a lattice-regulator coefficient. It is not B's proper-time scheme, which assigns the constraint only through its edge rule and does not define the L2-reference classical entropy of an off-shell constraint.

### (v) Edge sector and Moyal remainder

- **Edge sector.** In `A~`, the Gauss charge at the deformed cut is the flat flux through `dR_eps` (for the flow part of `O_eps`, `V_eps = range 1_{R_eps}` componentwise at leading order, by 210 (iii)). B's edge rule (one charge density, edge operator with the principal symbol of the G-Laplacian) applies with that boundary. Its U(1) edge, Kabat and holonomy readings stay one term: the relabelling supplies none.
- **Moyal remainder.** `Y - Y_0 = s a_S b^T (A_b - 2)` is `O(|b|^3)` on smooth functions, which is a Moyal correction. Its commutator with `1_R(J)` lives on segments crossing `dR`, with weight `s a_S b^T` constant along each segment. On smooth test functions its form is `O(|b|^2)` [S7: the order-b term cancels because the segment is symmetric, with coefficient 5/9 at `b^2` for the test pair; tooth: a one-sided segment leaves an order-b term]. Its size at the cutoff is not computed.

### Fork record (the `A`-variable no-go is bounded)

Hypotheses behind "the third term is at `L_UV^2`", and the relaxation explored for each:

1. **214's variable.** Relaxed to B's variable: the term vanishes, exactly at the order of `Y_0`. This is the positive result.
2. **L2 reference of the classical term.** The term is a reference Jacobian plus a reassignment of the state. In B's normalisation (edge-operator symbol fixed) the edge unit is unchanged. Not further explored: fixing the reference is a matrix-theory question (avenue 3 below).
3. **Leading order in `|b|`.** The Moyal remainder is `O(|b|^2)` on smooth functions. Its order at the cutoff is open.
4. **One mode, `b_2 = 0`.** Not relaxed. For `b_2 != 0`, `Y_0` acts with `b` across `Pi`, and the slice problem of 212 (iii) returns.
5. **State held fixed.** Not relaxed. `omega_eps` is not constructed in either variable.

Ranked open avenues (derivation-first):

1. **Construct the first-order state `omega_eps` in B's variable** at the constant block's first order, in the Poisson limit. With the flat constraint, B's scheme then gives the full first-order area term as state + cut (211 for the bulk, B's edge rule at `dR_eps`). The output would be derivation-grade data for the centre / state sub-problem of route (b). It is gated on the off-shell structure for `F != 0`: the Faddeev-Popov paragraph says the quadratic action is not gauge invariant for `F != 0`.
2. **The order of the Moyal remainder `[Y - Y_0, 1_R]` at the cutoff,** with B's proper-time limits. The structure is that of 210 (ii) (even weight along the segment), but that result is not transferred.
3. **Modes with `b_2 != 0`**, combined with R2 of the scout (cover-lift).
4. **(Bottom; likely the same normalisation statement)** The reference of the classical term from the matrix theory. This is gated on the author's double-counting flag (below).

## Claim classification

| Claim | Class |
|---|---|
| `s(y+tb)=s(y)`; `D_eps = (1+eps Y) d` with the exact segment average | established (exact identity) |
| factorisation of `d + eps Xi_r` into the `Y` part and the `-Xi_h` cut part | established (exact, first order) |
| `A_b = 2 + (b.d)^2/3 + ...`, so `Y = Y_0 + O(|b|^3)` | established (series) |
| `omega_0 (dX) theta_0 = 1 + eps Y_0`; `(1 - eps Y_0) A` = pull-back of `a omega_X` | established at Poisson order (exact rational arithmetic) |
| `beta_eps` is symplectic, commutes with every `1_R(J)` and with the 212 cut to first order | established |
| `n~ = n + 2 eps s (b.n) a_S`; 214 (iv)'s centre tilt is the relabelling | established (leading `|b|`) |
| no third term in `A~`: total = state + cut | conditional (differentiability; Poisson order) |
| identity third term in A = dressed-state term - Jacobian | established at leading `|b|` (finite-dim exact, lattice-checked) |
| `L = alpha (tr Y - 3 n.Y n)` | established in the frozen model (symmetry + two exact vanishings) |
| `alpha ≈ 0.0073, 0.0084` per spacing squared, nonzero | numerical (tier 3, lattice regulator) |
| both terms of (iii) are volume-extensive and cancel to the boundary term | numerical (tier 3) |
| B's edge rule applies at `dR_eps` in `A~`; the one-term reading is unaffected | conditional (B's edge rule and normalisation are inputs) |
| Moyal remainder `O(|b|^2)` on smooth functions | established (symbolic); its order at the cutoff is unresolved |
| `omega_eps`, the reference of the classical term, `b_2 != 0` | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`.

- **Placement:** one new paragraph, inserted directly after the item-214 paragraph ("The Gauss law, its centre and the automorphism alpha_eps at first order ...") and before A's Missing step.
- **Anchor:** the full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`, which occurs exactly once in PRE. The short form occurs 9 times.
- **Nothing is replaced or removed.**
- **Refs:** `sec:status-B` (x1) and `ass:emergent-op` (x1), both verified.
- **No new labels, no citations, no status-label change.**
- **Payload:** `payload_src_appH_r1.tex` (LF source) becomes `payload_appH_r1.crlf.tex` (CRLF).

```latex
\paragraph{The first-order Gauss law as a change of variable, and the order of the third term (derivation within the class; not closure).}
Keep the setting and notation of the preceding paragraph, and let \(\mathcal A_b\) act on the test functions of each component by \(\mathcal A_bv(y)=\int_{-1}^{1}v(y+tb)\,\mathrm dt\).

(i) \emph{The Gauss operator.} Since \(q\cdot b=0\), \(s(y+tb)=s(y)\) for every \(t\), so \(\Xi_s\lambda(y)=s(y)\bigl(\lambda(y+b)-\lambda(y-b)\bigr)\), and exactly
\[
  D_\epsilon=(1+\epsilon\mathcal Y)\,\partial,\qquad
  \mathcal Yv=s\,a_S\,\bigl(b\cdot\mathcal A_bv\bigr).
\]
Hence, to first order,
\[
  \partial\lambda+\epsilon\Xi_r\lambda=\bigl(1+\epsilon(\mathcal Y-\Xi_h)\bigr)\,\partial(\lambda+\epsilon\Xi_h\lambda):
\]
of the tilt \(1_R\Xi_r\psi\) of item~(iv) of the preceding paragraph, the part \(-\Xi_h\) is the pull-back of the cut, and the rest is \(\mathcal Y\).
On smooth functions \(\mathcal A_b=2+\tfrac13(b\cdot\partial)^2+O(\lvert b\rvert^4)\), so \(\mathcal Y=\mathcal Y_0+O(\lvert b\rvert^3)\), with \(\mathcal Y_0v=2s\,a_S\,(b\cdot v)\) a multiplication that mixes the components.

(ii) \emph{The variable.} With \(\zeta=\theta_0a\), the gauge transformation is \(\delta a^\mu=-\{X^\mu,\lambda\}\) at the order of \(\mathcal Y_0\), and \(\tilde A=(1-\epsilon\mathcal Y_0)A\) is, to first order, the pull-back to the coordinates \(y\) of the variable of the paragraph on locality of the coupling on the replica cover in Section~\ref{sec:status-B}, formed with the bivector \((\partial X)\theta_0(\partial X)^{\mathrm T}\) of \(X\) in place of \(\theta_0\).
Then \(\delta\tilde A=\partial\lambda\) up to \(O(\epsilon\lvert b\rvert^3)\), for every mode with \(b_2=0\).
The map \((A,E)\mapsto(\tilde A,(1+\epsilon\mathcal Y_0^{\mathrm T})E)\) is symplectic, and as a multiplication it commutes with \(1_R(J)\) for every \(R\), and to first order with the cut of item~(ii) of the third preceding paragraph.
In \(\tilde A\) the invariant subalgebra and its centre at a cut are therefore those of the flat Gauss law, and at \(1_R(J)\) the centre is generated by the normal flux of \(\tilde E\), which in \(E\) is the flux along \(\tilde n=n+2\epsilon s\,(b\cdot n)\,a_S\); the tilt of the centre at the fixed cut in item~(iv) of the preceding paragraph is this relabelling.
This does not contradict item~(iii) there, which concerns operators acting in the same way on each component.

(iii) \emph{The third term.} Take the deformed cut directly, as item~(i) of the preceding paragraph allows for every closed space.
In \(\tilde A\) the constraint does not depend on \(\epsilon\) at the order of \(\mathcal Y_0\), so the first-order change of the entropy of the invariant subalgebra with its centre, if it is differentiable, is the change of the state with the cut held fixed plus the change of the cut with the state held fixed, for magnetic modes as well, with no third term.
In \(A\), with the state held fixed, the third term equals the change of the state \(\omega_0\circ\beta_\epsilon\), \(\beta_\epsilon\) the map above, at the flat Gauss law, minus the derivative of \(\tfrac12\ln\det\) of the Gram matrix of the \((1+\epsilon\mathcal Y_0)u_k\), with \(u_k\) an \(L^2\)-orthonormal basis of the centre: a change of the reference of the classical term.
The conditional term is not changed by the relabelling.

(iv) \emph{Its order in \(A\).} Where \(\partial R\) is the tangent plane and \(\mathcal Y_0\) is frozen, let \(Y\) be the symmetric part of \(\mathcal Y_0\).
Rotations about \(n\), the reflections, the vanishing for \(Y\) a multiple of \(1\), which leaves the range of \(D_\epsilon\) unchanged, and for antisymmetric \(\mathcal Y_0\), which rotates the components of the componentwise vacuum, give the third term per unit area as
\[
  \alpha\,\epsilon\,\bigl(\operatorname{tr}Y-3\,n\cdot Yn\bigr)
  =2\alpha\,\epsilon\,s\,\bigl(a_S\cdot b-3(a_S\cdot n)(b\cdot n)\bigr).
\]
On a lattice normal to \(\partial R\), with continuous tangential momenta and the componentwise vacuum, \(\alpha\) is about \(0.0073\) and \(0.0084\) times the inverse square of the lattice spacing in two discretisations of the cut, with the classical part dominant and the conditional part of either sign.
The two terms of (iii) are each of the order of the volume and cancel to this boundary term.
So in \(A\) the third term is of order \(\LUV^2\), while in \(\tilde A\) it vanishes; the difference is the reference of the classical term and the expression of the state.

(v) \emph{The edge sector.} In \(\tilde A\) the Gauss charge of the paragraph on locality of the coupling on the replica cover is the flux through the boundary of the deformed cut, so the edge sector recorded there enters with that boundary, and its \(U(1)\) edge, Kabat and holonomy readings remain one term: the relabelling supplies none.
The part \(\mathcal Y-\mathcal Y_0\), of order \(\lvert b\rvert^3\), is a Moyal correction; its commutator with \(1_R(J)\) lives on the segments that cross \(\partial R\), with a weight constant along each, and its form on smooth test functions is of order \(\lvert b\rvert^2\), the order-\(\lvert b\rvert\) terms cancelling.

These are exact identities in (i) and (ii), an exact reduction in (iii), a symmetry statement with lattice computations in (iv), and an exact statement with a symbolic expansion in (v).
They do not construct \(\omega_\epsilon\) in either variable, fix the reference of the classical term, compute the part \(\mathcal Y-\mathcal Y_0\) at the cutoff or with the proper-time limits, or include the background electric field in the constraint.
They do not treat \(b_2\neq0\), several Fourier components or orders beyond the first, identify the regions with diamonds without Assumption~\ref{ass:emergent-op}, derive the dictionary assumption, and close nothing in Problem~A.
```

(Byte-identical to `payload_src_appH_r1.tex`, sha1 of the LF source `0c438b407b306aa9c907314be9a74d0f2f2e7772`; CRLF payload `payload_appH_r1.crlf.tex`, INS `74ea100e0f175a5b2b443ff3afd7ce7de0af653a` / 5889 B.)

**Stale passages elsewhere.** 214's closing sentence says it does not "relate the centre to the edge sector of Section B" or "compute the third term in the continuum". These remain literally true of 214. The new paragraph supplies the relation and the order. No edit to 214 is proposed: minimal insertion.

## Verification scripts

- `latcore.py`: the lattice core, covering the vacuum, the cut, the tilted constraint, the entropy with centre (classical L2 + conditional), and the dressed state with its Jacobian.
- `verify_301.py`: parts S1-S7 (sympy, exact) and L1-L5 (lattice). Off-default set: `--offdef` (different seed/rational data, test functions, `k`, sizes, step, nonsymmetric `Y`, and a coarser `k` grid).
- `make_payload_r1.py`: payload guards, positive controls, splice and POST.

Reproduction pack (from repo root):

```
python proposals/301-a-third-term-order/verify_301.py            -> verify_301.out        (ends "ALL PASS"; alpha = 0.0073, 0.0084)
python proposals/301-a-third-term-order/verify_301.py --offdef   -> verify_301_offdef.out (ends "ALL PASS")
python proposals/301-a-third-term-order/make_payload_r1.py       -> make_payload_r1.out
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/301-a-third-term-order/appH-microscopic-proofs-spliced-r1.tex
```

Expected invariants:

- S7: the order-b coefficient is 0 and the `b^2` coefficient is 5/9.
- L2: `-0.092519` at three sizes.
- L3: the identity holds to 1e-6, and the Jacobian doubles with N.
- L5: `alpha` is 0.0073 / 0.0084.

The generator lines (PRE / INS / POST / CTRL / CERT) are pasted below.

```
# make_payload_r1.out
source 0c438b407b306aa9c907314be9a74d0f2f2e7772 5846 B
PRE a217fd3e3768aa8c92cfea892fd32d8f7759d426 1716987 B
anchor: full Missing-step anchor occurs exactly once (short form occurs 9 times)
CTRL-FIRED anchor-uniqueness
anchor context: preceded directly by the item-214 Gauss-law paragraph (no other paragraph in between)
CTRL-FIRED anchor-context
pinned token counts: \ref=2, \eqref=0, \cite=0, \mathcal=23, \Xi=6, \partial=10, \epsilon=17, \LUV=1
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
CTRL-FIRED cite:NoSuchKeyKit1999
CTRL-FIRED new-label
CTRL-FIRED escape-tail
CTRL-FIRED inline-split
CTRL-FIRED double-backslash-cmd
CTRL-FIRED orphan-name
CTRL-FIRED token-count:\ref
refs: sec:status-B (x1), ass:emergent-op (x1); labels verified by the kit label guard
backslash-survival: CLEAN
CTRL-FIRED backslash-survival
escape-prone commands survive; CTRL-FIRED escape-prone
status/process tokens: CLEAN
CTRL-FIRED status-tokens
CTRL-FIRED process-tokens
numbers in payload: [b'0', b'0.0073', b'0.0084', b'1', b'12', b'13', b'2', b'3'] ; unlisted: []
CTRL-FIRED number-provenance
verify outputs (default, off-default): ALL PASS, every PASS line relied on present; alpha values match payload
CTRL-FIRED verify-output
INS 74ea100e0f175a5b2b443ff3afd7ce7de0af653a 5889 B
POST 0e12e1b9f1a81433ce196c974f76f3804b238404 1722876 B (= PRE + INS, recomputed by slicing)
insertion line 3018

# cert-r1.log
compile certificate (cert): out-of-repo copy of namcg-book7.tex, chapters/, bib/, figs/, frontmatter/, graphics
0e12e1b9f1a81433ce196c974f76f3804b238404 chapters/appH-microscopic-proofs.tex (1722876 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 686 pages, 4783964 bytes
probe 'The first-order Gauss law as a change of variable': 1
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```

## Decisions Taken

- **Frame.** Decision: compute in the deformed-cut frame, as the task directs, rather than 214's `alpha_eps`-pulled frame. Reason: in the pulled frame the constraint picks up `-Xi_h` from the cut, which mixes the cut term into the "third term". The direct frame separates the variable part `Y` cleanly.
- **Headline.** Decision: present the positive statement (no third term in B's variable) as the headline, and the `A`-variable area-order coefficient as the bounded fork datum. Rejected: headlining "the third term is at `L_UV^2`". That is true only in 214's variable with the L2 reference, and it is a relabelling.
- **The two lattice values.** Decision: state them with "about" and the regulator caveat. Rejected: omitting them. They show that the choice of variable is not innocuous at area order.
- **214's closer.** Decision: do not edit it (minimal insertion).

## Milestone assessment

Routine, with substance. The package dissolves the "third term" obstruction of 214 (iv) at Poisson order by identifying it with a change of variable that B already uses. It does not derive a critical-path step: `omega_eps` and the reference are open. Not a breakthrough candidate.

## Status-label recommendation

- **Current critical-path set** (Chapter 17 `sec:ch17-done` and the ledger): A, B, C, D1, E, F, G-derived, N.
- **Affected label:** A, which stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No change is recommended.

## Author decision needed

None for this package.

**Recorded only, not decided: the author-flagged double-counting question** (the Gauss-law representation-dimension area term vs B's heat-kernel coefficient). This package shows that the L2 reference of the classical (Shannon) term is variable-dependent at area order, and at volume order. Between 214's `A` and B's `A~`, the classical entropy differs by the Gram Jacobian of `1 + eps Y_0`. So any area term assigned to the classical or representation part of a Gauss-law decomposition carries this reference dependence unless the matrix theory fixes the reference. This is consistent with the boundary-local ambiguity of the centre choice in Casini-Huerta-Rosabal (arXiv:1312.1183, abstract verified). That is an analogy only. Nothing in the payload cites or uses it.

## Remaining open step

To close the original target, the first sub-problem of route (b) still needs, for this mode class:

- the state `omega_eps` of the first-order Gaussian action, in B's variable (on or off shell);
- the reference / normalisation of the classical term from the matrix theory;
- the Moyal remainder at the cutoff;
- `b_2 != 0`, several modes and higher orders;
- the identification with `H_D` (the second sub-problem), which is untouched.

Assumption `ass:dictionary` is not used here and is not derived.

## Special instructions for the gatekeeper

- Do not let the payload be read as "the third term is zero in general". It vanishes in `A~` at the order of `Y_0` (Poisson / leading `|b|`). In `A` it is at area order with the L2 reference. Both statements are in (iii) and (iv).
- **Re-check S5's sign convention against 214 (i)** (`delta A = +D_eps lam`). The factor 2 in `Y_0 = 2 s a_S b^T` must reproduce 214's `a_S Xi_s ≈ 2 s a_S (b.d)`.
- **Re-check the claim that `beta_eps` preserves the 212 cut to first order.** It needs `[Y_0, O_eps]` only at order `eps^2`.
- **Re-run the lattice at off-default values.** Is `alpha` positive in both variants, with the conditional part of either sign? The two `alpha` values are lattice-regulator numbers, not B-scheme values.
- **"The two terms of (iii) are each of the order of the volume":** check against L3 (the Jacobian doubles with N).
- **The L-identity is exact for a multiplication preserving the cut.** The variant-2 antisymmetric tooth shows the zero fails when the map breaks the cut.
