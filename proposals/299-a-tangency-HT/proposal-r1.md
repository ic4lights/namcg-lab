# Proposal 299-a-tangency-HT, round 1 (proposed ordinal 213)

## Result

**First-line claim.** In the pairing with smooth vectors of item 209 (iv), the tangency set
T = {z in dR : b_J.n = 0} is inert at relative order |b|^2, uniformly and for every zeta_J, provided T has measure
zero in dR. The support hypothesis of 209 (iv) can therefore be dropped. In this pairing, H_T is derived rather
than assumed.

What is established, and in which class:

1. **Transverse-line form (exact).** Work in midpoint variables z = y + b/2, with W the centred segment average of
   omega and U the endpoint mean. Then, exactly:
   - <zeta_J.d omega>_y = zeta_J.dW(z) and <b_J.d omega>_y = b_J.dW(z);
   - a pair crosses dR if and only if |U - 1/2| < |b_J.dW|/2;
   - on crossing pairs, kappa = (1/2) cos(q.z) zeta_J.dW / |b_J.dW|.

   Take a line z + R nu with nu orthogonal to b_J. Near T the normal is such a direction. On that line the crossing
   set is |v| < eps|f| with v = U - 1/2. The line integral of G/|f| is

       2 eps G0 + (2 eps^3/3)(f0^2 G2 + 2 f0 f1 G1 + 2 f0 f2 G0 + f1^2 G0) + O(eps^4).

   This is checked symbolically. The expansion has no inverse power of f0 = b_hat.dW, so it stays uniform as the
   line approaches T.
2. **Size of kappa near T (exact, for a nondegenerate tangency with zeta.n != 0).**
   - kappa is unbounded at every |b|.
   - kappa is in L^p_loc for every p < 2 and is not in L^2.
   - The boundary-centred pairs (tau = 1/2) cross dR only beyond |b_J|/4 from T along b_J. This is exact for an
     ellipsoid and holds at leading order in general. The full tau range occurs only beyond |b_J|/2.
   - On boundary-centred pairs, |kappa| reaches order |b|^-2.
3. **The 209 (iv) pairing without the support condition (uniform expansion).**
   - The pairing <phi, dP_omega psi> equals -int_dR cos(q.y)(zeta.n) phi-bar psi dsigma + O(|b|^2), uniformly.
   - The transverse lines through a delta-neighbourhood of T contribute their R_eps share up to O(|b|^2 delta),
     for every delta, including delta < |b|.
   - omega enters at relative order |b|^2 at T as well.
   - The result holds for b_2 = 0 and b_2 != 0 (general b_J != 0), for the four J_mu and for the slice tuple. For
     b_J = 0, kappa = 0 (209 (v)).
   - Counterexample: if T contains an open part of dR (a stadium side parallel to b), the formula fails at O(1).
4. **Consequences for 209 (vi), 210 (iv), 211 and 212.**
   - 209 (vi): H_T follows from the slow-variation input of 209 (vi), provided that input holds up to T.
   - 212 (ii): no bounded Xi realises T_kappa, so the cutoff is necessary. It is removable in every pairing with a
     bounded kernel, with error O(|zeta| M delta).
   - Window, replica data (conditional on the 210 (i) input and a kernel bound of order Lambda^3, which holds for
     the entropy and for n = 2): the window contributes at relative order |b|Lambda. omega enters it at relative
     order (|b|Lambda)|b|/l_omega.
   - Outside the window: the (z,tau) weight has an R-only odd part, (1-2tau) b_par.d(b.n)/(2|b.n|), of order
     |b|/s. It is verified numerically to 2 per cent.
     - For the entropy (frozen half-space, 211 moment), this part has a bounded density at T. The tangency points
       then contribute at relative order (|b|Lambda)^2, through R alone.
     - For n = 2, 3, 4 (estimate; it requires transferring 211's normal-b moment to oblique b) the R-only part
       grows like s^(2/n-2). For n = 2 the result is a log. For n = 3, 4 it is a power. For n = 4 it does **not**
       tend to zero with |b|.
     - The omega-dependent part near T has an integrable density for the entropy and for n = 2, 3, 4. The tangency
       points add no omega-dependence beyond the orders of 211.

**Verdict on H_T**, item by item:

| Item | Status of H_T |
|---|---|
| 209 (iv) pairing | DERIVED (uniform O(\|b\|^2)) |
| 209 (vi) | reduced to the slow-variation input extended to T |
| 212 (ii) cutoff | removable in pairings |
| 210 (iv) / 211, omega-independence (target O1-a) | holds at the stated orders, under the existing kernel inputs |
| 210 (iv) / 211, identification with 1_{R_eps}(J), entropy | holds (relative \|b\|Lambda from the window, (\|b\|Lambda)^2 beyond it) |
| 210 (iv) / 211, identification with 1_{R_eps}(J), n = 2 | holds up to a logarithm (estimate) |
| 210 (iv) / 211, identification with 1_{R_eps}(J), n = 3, 4 | **not supported** by the frozen-cone first order (estimate). This is a bounded, R-only obstruction to the identification. It is not an omega-dependence. |

Problem A stays OPEN; nothing is closed.

## Target and status

- **Problem A, infrared dictionary.** Ledger label (appH L15-22): Status OPEN; Priority CRITICAL PATH for the
  matrix-derived label; Completion PROGRAMME CONDITIONAL.
- **Original target** (ch17 `sec:ch17-done`, item 1): ass:dictionary derived, or the chains of the other items
  re-derived without it. Route (b) includes constructing the Presentation-A algebra on nonconstant backgrounds and
  an error-controlled region-diamond identification (appH Missing step, L2904-2932 pre-splice).
- **Gating.** ch17 L690-693: a B or F derivation invoking ass:dictionary is DERIVED only after A. Chain 4 works on
  route (b), sub-problem 1, at first order.
- **Frontier edge:** `A.HT-tangency-resolution-controlled`, rank 5. Its sources are review-295-r2 avenue 3 and
  review-296-r2 avenue 4.
- **Classification of this package:** PROGRAMME-CONDITIONAL.
  - The pairing lemma is derived within the class: constant block, one mode, first order.
  - The replica-data parts are conditional on the existing inputs: 210 (i), the frozen cone of 211, and B's
    hypotheses.
- **No discrepancy found** between the ledger label and ch17.

## Source reading

The reading was a digest plus targeted reads; it was not a full scan. `make_digest.py --check` printed
`DIGEST CURRENT`. Per memory, this is not evidence of freshness, so I re-hashed appH: PRE
29d16eeef5a06d545306fbe46fc1fc2608a08d5a, 1699077 B, matching the pin.

Read in full:
- appH L2599-2932: items 208-212 (Weyl calculus cut, 209, 210, 211, 212) and A's Missing step.
- the Problem A ledger label;
- ch17 L683-725;
- reviews 295-r2, 296-r2, 297-r2 and 298-r2: Scope sections and H_T mentions;
- the frontier.yaml edge and its post-296 notes;
- the bridge note `reports/visual/inbox-staging/20261227-38-a1x-tangency-verdict.md`;
- the board caption `../visual/swarm/board/pr_a1x_tangency.caption.md` (sections 1-4 read; the PNG was not opened).

Item 207 was not re-read beyond its role as the paragraph that 208 cites. Nothing in this package uses 207.
`label_index.py ass:emergent-op`: defined at ch08 L288, used in appH; it is the only `\ref` in the payload. No
definition, assumption, scope or status passage changes, so protocol 3(c) does not apply.

## Research and reasoning

### 1. Exact rewriting
Put z = y + b/2 and q.b = 0. Then:
- <zeta_J.d omega>_y = int_0^1 zeta_J.d omega(y_J + u b_J) du = zeta_J.dW(z);
- <b_J.d omega>_y = omega(z+b/2) - omega(z-b/2) = b_J.dW(z);
- with u_pm = omega(z pm b/2), the pair crosses iff (u_+ - 1/2)(u_- - 1/2) < 0, iff |U - 1/2| < |u_+ - u_-|/2;
- 1_R(y) - 1_R(y+b) = -sgn(b_J.dW) on crossing pairs, so kappa = (1/2) cos(q.z) zeta_J.dW / |b_J.dW|, with
  cos(q.y) = cos(q.z).

All of this is exact. Tier A checks the per-line consequence. The tier-B quadrature uses this form and reproduces
the leading term.

### 2. Per-line lemma
Fix a line z0 + w nu with nu orthogonal to b_J and nu.dU != 0, and use v = U - 1/2 as the coordinate. With
eps = |b|/2 and f = b_hat.dW as a function of v, the crossing set is |v| < eps|f(v)|. For f0 != 0 this is a single
interval about 0, provided eps|f1| < 1.

Substitute v = eps f0 s. The integrand eps G/g(s) has g = 1 + eps f1 s + eps^2 f0 f2 s^2, and the endpoints
s_pm = pm 1 + eps f1 + ... carry no inverse power of f0. Sympy gives

    H/eps = 2 G0 + 0*eps + eps^2 * 2(f0^2 G2 + 2 f0 f1 G1 + 2 f0 f2 G0 + f1^2 G0)/3

(A1-A3). A numeric check with exact roots, f0 from 1 down to 1e-9, gives |H - 2 eps G0|/eps^3 <= 0.43 (A4).

Then ∫kappa F dl = (1/4eps) ∫ G̃/|f| dv with G̃ = cos(q.z)(zeta.dW) F / |nu.dU|. This equals G̃0/2 + O(|b|^2), which
is -(1/2) cos(q.z)(zeta.n) F / |nu.n| at the crossing with dR. The O(|b|^2) comes from U = omega + O(|b|^2),
dW = d omega + O(|b|^2), and F = 2 phi-bar psi + O(|b|^2) because F is even in b at the midpoint.

The 1/|b_J.dW| singularity of kappa is cancelled exactly by the interval length. The transverse lines are the
coordinates in which the measure kappa dz is regular through T.

### 3. Consequences for kappa
At a nondegenerate tangency, f0 is proportional to the distance d of the line from T. On the line, kappa is of
order 1/(|b|d) on an interval of length of order |b|d, which gives:
- ∫|kappa|^p dl ~ d^(1-p): D1 gives exponents 0.0000, -0.5000 and -1.0000 for p = 1, 1.5, 2;
- sup |kappa| ~ 1/d: D2 gives exponent -1.0000, with sup 1.1e7 at d = 1e-5|b|.

So kappa is in L^p_loc for p < 2 and not in L^2_loc. This is consistent with 209 (ii) (T_kappa unbounded).

Window for an ellipsoid Q < 1. Q(z pm b/2) = 1 pm z^T A b + Q(b)/4 for z in dR. So the boundary-centred pair
crosses iff |z^T A b| > Q(b)/4, that is, at distance |b|/4 from the diametral plane along b (E1: 0.2500 at all five
|b|). The full tau range needs chord length >= |b|, that is, distance >= |b|/2. For general smooth R these hold at
leading order in |b|/rho, from |d_t omega| > (|b|/4)|d_t^2 omega| near T.

### 4. Pairing (209 (iv)) through T
Decompose F with a partition of unity:
- away from T, use 209's (z,tau) argument, or the same per-line lemma with nu oblique;
- near T, use lines along the normal at T.

Summing the per-line results gives the uniform statement. It needs T to be null in dR. If b.dW vanishes identically
on a set of lines of positive measure, nothing crosses there, while the formula predicts nonzero (C3: stadium,
L = -0.445, I = -1e-5).

Tier B quadrature, resolution-controlled: each crossing interval is integrated exactly between computed roots with
48-point Gauss-Legendre, and the outer integral is split at t_T. Default and off-default sets:
- two ellipses, a disc, a rotated ellipse with a cubic profile, an oblique b with an asymmetric T, an anisotropic
  omega, zeta oblique, normal, near-gauge and gauge;
- a 3-D ellipsoid with its tangency curve.

Results:
- slopes 1.969-2.005 for the pairing;
- fitted O(|b|) coefficient below 2e-3 |L| (mostly about 2e-5);
- per-line deviation <= 2.5|b|^2 down to |t - t_T| = 1e-6|b| (B7);
- slab error / (|b|^2 delta) about 2.1 at delta = 0.01|b|, 0.25|b| and |b|, and about 4.8 off-default (B8).

Teeth:
- dropping the |b|/4 window gives O(|b|)/|L| = 0.76 (C1);
- off-centre averages give O(|b|)/|L| = 0.079 (C2);
- the stadium gives an O(1) failure (C3).

omega-dependence through T: two profiles with the same R differ at slope 3.94 (tanhQ vs cubic reparametrisation)
and at 1.960 (tanhQ vs anisotropic, B6b). So the dependence is at most O(|b|^2) and the order |b|^2 is attained.

### 5. Replica data
Under 210 (i), the first-order change is ∫kappa K_n dz.

**(a) Window.** By §2, |kappa| dz has per-line mass <= C|zeta|. The lines within delta of T therefore contribute
<= C|zeta| delta sup|K_n|.
- With delta ~ |b| and |K_n| <= C Lambda^3 (the bound of 210 (iv); 211 found it holds for the moment for the entropy
  and n = 2), the window contributes at relative order |b|Lambda against the area-term change Lambda^2|zeta|.
- Inside the window, omega enters only through f1, f2 and the G_k of §2, at relative order |b|/l_omega. The
  omega-dependent window part is therefore at relative order (|b|Lambda)|b|/l_omega, which is 1/(Lambda l) below
  211's entropy order.

**(b) Outside the window**, use the (z,tau) parametrisation with weight kappa|b.n|. For pair midpoint
z' = z + (1/2 - tau)v, 1/(b.dW(z')) varies along v through d(b.n) on dR. The weight is

    (1/2)cos(q.z)(zeta.n)[1 - (1-2tau) b_par.d(b.n)/(2|b.n|)] + (bounded-ratio terms) + O(|b|^2).

F1 checks this on the B1 ellipse at |b| = 0.002 and 0.001 and s/|b| from 8 to 120: |odd moment| / (II/(6|b.n|))
lies in [0.981, 1.018], and the residual is odd in s, the gauge share. The odd term is R-only and of order |b|/s.

This odd term meets the odd frozen half-space kernel (210 (ii)) through the first moment of K_n:
- **Entropy.** M1[K] = |b.n| Phi(V)/(3 pi |b|^4) (211 (iv) moment divided by |b.n|). The product is bounded at T.
  Integrated, it gives relative (|b|Lambda)^2 l/rho, R-only.
- **n = 2, 3, 4 (estimate).** Use 211's normal-b scaling M1[K_n] ~ Lambda^3 (|b.n|Lambda)^(2/n-1), transferred to
  oblique b by the frozen-kernel factor e^{-|b_par|^2/4s}. That factor is >= e^{-(|b|Lambda)^2/4} for
  s >= Lambda^-2. With b.n ~ |b|s/rho, the density is
  ~ (|b|/s) Lambda^3 (|b| s Lambda/rho)^(2/n-1) ∝ s^(2/n-2). Integrating from s ~ |b|:
  - n = 2: |b|Lambda ln(rho/|b|);
  - n = 3, 4: (|b|Lambda)^(4/n-1) (Lambda rho)^(1-2/n). At n = 4 this is (Lambda rho)^(1/2), independent of |b|.
- **omega-dependent odd part.** It has relative size |b_par|/l_omega. It comes from the rotation of dW across the
  layer, which is 209's (1 - n_omega n_omega^T) d ln|d omega| term. It stays bounded at T, so its density
  ∝ s^(2/n-1) is integrable for all n, and the entropy order (|b|Lambda)^2 l/l_omega of 211 is reproduced. The
  same mechanism, the odd part of r, is what 210 (iv) and 211 name.

**(c) 211's split.** V = 2 h-bar b is unbounded on crossing pairs near T, with |V| ~ 1/|t - t_T|. 211's flow and
remainder densities are therefore not separately integrable through T. Their b_par.dh terms are tangential
divergences up to h(b.n)H. The coefficient of b_par.dh in 211's entropy remainder contains
-4 b_n^2 Phi/(24 pi |b|^4) = -b_n^2 Phi/(6 pi |b|^4). That is exactly (1/2) of M1[k] = b_n^2 Phi/(3 pi |b|^4),
matching §5(b). The b_n-independent part is the tangential-divergence piece. This reading is not stated in the
payload, which claims only what (a) and (b) give.

### Literature
None is needed. The tangency analysis is elementary calculus on the printed objects. No citation is added.

### Visual lead (credit; not used as evidence)
The visualization swarm's A1-X figure (bridge note 38, board caption) named the test: is the window part
o(|b|^2) or larger, and for which zeta_J?

| Lead item | Independent check |
|---|---|
| Window half-width about 0.275\|b\| | **Not reproduced.** Exact value \|b\|/4 for the ellipse (0.2500 at five \|b\| on their model); the 10% excess is most likely their grid resolution. |
| max\|kappa\| ~ \|b\|^-2 on boundary-centred pairs | Confirmed: exponent -1.998, \|b\|^2 max\|kappa\| from 4.47 to 4.54 on their model. Over all crossing pairs sup\|kappa\| is infinite at every \|b\|. |
| kappa ~ 1/(\|b\|s) | Consistent with §3. |
| J_1 = int kappa^2 ds ~ \|b\|^-3 | Consistent with kappa not in L^2. |

The answer to the named test:
- For the window |t - t_T| <~ c|b|, the part is O(|b|) and equals its R_eps share up to O(|b|^3).
- For a fixed angular window |b_hat.n| < c, the part is O(c), and it is the R_eps share up to O(|b|^2).

This holds for every zeta_J. The parallel class zeta_J || b_J is exact by oddness (B5). The picture's divergence is
cancelled by the measure.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | Midpoint identities, crossing criterion, kappa formula | established (exact identity) |
| C2 | Per-line lemma: 2 eps G0 + O(eps^3), coefficients polynomial in f0 | established (symbolic series; numeric check) |
| C3 | kappa unbounded at every \|b\|, in L^p (p<2), not L^2, at a nondegenerate tangency with zeta.n != 0 | established |
| C4 | tau = 1/2 window \|b\|/4 and full-range threshold \|b\|/2 | established for the ellipsoid; leading order in general |
| C5 | 209 (iv) pairing uniform O(\|b\|^2) without the support condition, T null; slab O(\|b\|^2 delta) | established as a uniform expansion (per-line lemma plus partition of unity), quadrature-checked in 2-D and 3-D |
| C6 | Failure when T has an open part | established (counterexample C3) |
| C7 | H_T of 209 (vi) follows from slow variation extended to T | conditional (on that input) |
| C8 | No bounded Xi realises T_kappa; cutoff removal O(\|zeta\| M delta) in bounded-kernel pairings | established (the first is an operator inequality; the second follows from C2) |
| C9 | Window contributes at relative \|b\|Lambda; omega part (\|b\|Lambda)\|b\|/l_omega | conditional (210 (i) input, Lambda^3 kernel bound for entropy and n = 2, B's hypotheses) |
| C10 | Odd weight (1-2tau) b_par.d(b.n)/(2\|b.n\|) outside the window | established at leading order in \|b\|/s (derivation plus F1 numerics) |
| C11 | Entropy: tangency R-only contribution at relative (\|b\|Lambda)^2 | conditional (frozen tangent half-space, 211 moment) |
| C12 | n = 2 log; n = 3, 4 power growth; n = 4 not vanishing with \|b\| | conjecture/estimate (needs the oblique-b moment of K_n) |
| C13 | omega-dependence near T integrable, so no enhancement of 211's orders | conditional (same inputs as C11; estimate for n = 2, 3, 4) |
| C14 | Lead's 0.275 not reproduced; \|b\|^-2 confirmed for boundary-centred pairs | established (numerics on their stated model) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. Insert one paragraph immediately before Problem A's Missing step.
- **Anchor**, which occurs once:
  `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`.
  The bare `\paragraph{Missing step.}` occurs 9 times.
- **Context:** the anchor is preceded directly by the item-212 paragraph closer "...derive the dictionary
  assumption, and close nothing in Problem~A.", and no other `\paragraph` lies between the 212 title and the
  anchor.
- **Kept text:** nothing is removed or replaced; all existing text stays.
- **Splice:** canonical splice; the insertion is at line 2904 of POST.

**Bytes:** PRE 29d16eeef5a06d545306fbe46fc1fc2608a08d5a / 1699077 -> INS 06c2acb7b7bf386a2f3206fd6ed1caa6c059783b / 9246
-> **POST c7104d63ed27fed4b9342241f6d37f0b49f23bc6 / 1708323** (= PRE + INS, recomputed by slicing).

Source: `payload_src_appH_r1.tex` (LF, sha1 d91dfe74..., 9190 B); payload `payload_appH_r1.crlf.tex`; spliced copy
`appH-microscopic-proofs-spliced-r1.tex`. LaTeX source (verbatim, LF):

```latex
\paragraph{The points where \(b\) is tangent to \(\partial R\) in the first-order change of \(P_\omega\) (derivation within the class; not closure).}
Keep the notation of the four preceding paragraphs, with one Fourier component, either tuple, \(b_J\neq0\) and any \(\zeta_J\), and let \(\mathcal T\) be the set of points of \(\partial R\) at which \(b_J\cdot n=0\).
The crossing condition involves only \(y_J\) and \(b_J\), and \(\phi\), \(\psi\) enter through smooth functions on \(\mathbb R^4\), so the statements below hold for \(b_2=0\) and for \(b_2\neq0\); for \(b_J=0\), \(\kappa=0\) by item~(v) of the fourth preceding paragraph.

(i) \emph{Transverse lines.} Put \(z=y+\tfrac b2\),
\[
  W(z)=\int_{-1/2}^{1/2}\omega(z_J+vb_J)\,\mathrm dv,\qquad
  U(z)=\tfrac12\bigl(\omega(z_J+\tfrac12b_J)+\omega(z_J-\tfrac12b_J)\bigr).
\]
Then exactly \(\langle\zeta_J\cdot\partial\omega\rangle_y=\zeta_J\cdot\partial W(z)\) and \(\langle b_J\cdot\partial\omega\rangle_y=b_J\cdot\partial W(z)\), the pair crosses \(\partial R\) if and only if \(\lvert U-\tfrac12\rvert<\tfrac12\lvert b_J\cdot\partial W\rvert\), and, since \(q\cdot b=0\), on the crossing pairs
\[
  \kappa=\frac{\cos(q\cdot z)}2\,\frac{\zeta_J\cdot\partial W}{\lvert b_J\cdot\partial W\rvert}.
\]
Let \(\nu\) be a unit vector orthogonal to \(b_J\) with \(\nu\cdot n\neq0\) on the part of \(\partial R\) considered; near \(\mathcal T\) the normal is such a vector.
On a line \(z+\mathbb R\nu\), with the coordinate \(v=U-\tfrac12\) and \(f=\hat b_J\cdot\partial W=\sum_kf_kv^k\), the crossing set near \(\partial R\) is the interval \(\lvert v\rvert<\varepsilon\lvert f\rvert\), \(\varepsilon=\tfrac12\lvert b_J\rvert\), and for smooth \(G=\sum_kG_kv^k\)
\[
  \int_{\lvert v\rvert<\varepsilon\lvert f\rvert}\frac G{\lvert f\rvert}\,\mathrm dv
  =2\varepsilon G_0+\frac{2\varepsilon^3}3\bigl(f_0^2G_2+2f_0f_1G_1+2f_0f_2G_0+f_1^2G_0\bigr)+O(\varepsilon^4),
\]
with no inverse power of \(f_0\).
Hence the integral of \(\kappa F\) along the line, for \(F\) smooth, is \(-\tfrac12\cos(q\cdot z)(\zeta\cdot n)F/\lvert\nu\cdot n\rvert\) at its intersection with \(\partial R\) up to \(O(\lvert b\rvert^2)\), uniformly as the line approaches \(\mathcal T\), where \(f_0\to0\).

(ii) \emph{The size of \(\kappa\) near \(\mathcal T\).} At a point of \(\mathcal T\) where \(\zeta\cdot n\neq0\) and the normal curvature of \(\partial R\) along \(b_J\) does not vanish, \(f_0\) is proportional to the distance of the line from \(\mathcal T\), and by (i) \(\kappa\) is of order \(1/(\lvert b\rvert\lvert f_0\rvert)\) on an interval of length of order \(\lvert b\rvert\lvert f_0\rvert\).
So for every \(b\) the function \(\kappa\) is unbounded on each neighbourhood of the point, integrable there to every power below \(2\), and not square integrable.
Each crossing pair near such a point crosses \(\partial R\) once, at \(z\) with fraction \(\tau\) as in the third preceding paragraph, but for \(z\) closer to \(\mathcal T\) along \(b_J\) than \(\tfrac12\lvert b_J\rvert\) only part of the range of \(\tau\) occurs, and the pair with \(\tau=\tfrac12\) only beyond \(\tfrac14\lvert b_J\rvert\), at leading order in \(\lvert b\rvert\) over the radius of curvature, and exactly for an ellipsoid; on those pairs \(\lvert\kappa\rvert\) reaches order \(\lvert b\rvert^{-2}\).
In this window of width of order \(\lvert b\rvert\) the expansions in \(\tau\) about the tangent half-space at \(z\) do not apply, while the transverse lines of (i) cover it.

(iii) \emph{The pairing without the support condition.} If \(\mathcal T\) has measure zero in \(\partial R\), then by (i), for all smooth \(\phi\), \(\psi\) with compact supports,
\[
  \langle\phi,\dot P_\omega\psi\rangle=-\int_{\partial R}\cos(q\cdot y)\,(\zeta\cdot n)\,\bar\phi\,\psi\,\mathrm d\sigma+O(\lvert b\rvert^2),
\]
uniformly, and the transverse lines through a \(\delta\)-neighbourhood of \(\mathcal T\) contribute the leading term over it up to \(O(\lvert b\rvert^2\delta)\), for every \(\delta\), also \(\delta<\lvert b\rvert\).
The condition on the supports in item~(iv) of the fourth preceding paragraph is therefore not needed, and \(\omega\) enters at relative order \(\lvert b\rvert^2\) also at \(\mathcal T\).
If \(\mathcal T\) contains an open part of \(\partial R\), such as a flat piece parallel to \(b_J\) on which \(\omega\) depends only on the normal coordinate, no pair crosses there and the formula fails at leading order.
In quadrature computations on transverse lines for two ellipses and a disc, with \(b\) along an axis and oblique, three profiles \(\omega\) with the same \(R\), \(\zeta\) oblique, normal and parallel to \(b\), and an ellipsoid, with \(\phi\), \(\psi\) centred on a point of \(\mathcal T\), the remainder and the difference between two profiles scale as \(\lvert b\rvert^{1.96}\) to \(\lvert b\rvert^{2.01}\), while omitting the pairs within \(\tfrac14\lvert b\rvert\) of \(\mathcal T\) along \(b\) leaves a term of order \(\lvert b\rvert\).

(iv) \emph{The inputs of the preceding paragraphs.} A kernel that varies slowly on the scale \(\lvert b\rvert\) up to \(\mathcal T\) meets the tangency points at relative order \(\lvert b\rvert^2\) by (iii), so the inertness of \(\mathcal T\) in item~(vi) of the fourth preceding paragraph follows from the slow variation if it holds up to \(\mathcal T\).
Since \(\lVert[\Xi,1_R(J)]\rVert\le2\lVert\Xi\rVert\) and \(T_\kappa\) is unbounded, no bounded \(\Xi\) has \([\Xi,1_R(J)]=T_\kappa\), and the cutoff of item~(ii) of the preceding paragraph is needed; by (i), with \(\kappa_\delta\) the weight cut off on the transverse lines within \(\delta\) of \(\mathcal T\), the pairing of \(T_\kappa-T_{\kappa_\delta}\) with a kernel bounded by \(M\) on the crossing pairs is at most a multiple of \(\lvert\zeta\rvert M\delta\).
Under the input of item~(i) of the third preceding paragraph, the window of (ii) therefore contributes to the first-order change of the \(\LUV^2\) term at relative order \(\lvert b\rvert\Lambda\) for a kernel bounded by a multiple of \(\Lambda^3\), which item~(iv) of the second preceding paragraph found for the moment for the entropy and for \(n=2\); \(\omega\) enters this contribution through \(f_1\), \(f_2\) and \(G\) of (i), at relative order \(\lvert b\rvert\Lambda\,\lvert b\rvert/\ell_\omega\).
Outside the window the weight on the pair at \((z,\tau)\) is \(\tfrac12\cos(q\cdot z)(\zeta\cdot n)\) times
\[
  1-(1-2\tau)\,\frac{b_\parallel\cdot\partial(b\cdot n)}{2\lvert b\cdot n\rvert},
\]
with the derivative taken along \(\partial R\), up to terms whose ratio to it stays bounded at \(\mathcal T\), which carry the dependence on \(\omega\), and terms of relative order \(\lvert b\rvert^2\); the odd term depends on \(R\) alone and is of order \(\lvert b\rvert/s\) at distance \(s\) from \(\mathcal T\).
With the frozen tangent half-space, whose kernel is odd in \(\tau\) by item~(ii) of the third preceding paragraph, it meets the first moment of \(K_n\).
For the entropy that moment is \(\lvert b\cdot n\rvert\,\Phi(V)/3\pi\lvert b\rvert^4\) by item~(iv) of the second preceding paragraph, the product is bounded at \(\mathcal T\), and outside the window the tangency points change the \(\LUV^2\) term only at relative order \((\lvert b\rvert\Lambda)^2\), through \(R\) alone.
If the moment of \(K_n\) of order \(\Lambda^3(\lvert b\cdot n\rvert\Lambda)^{2/n-1}\) found there for \(b\) normal holds for oblique \(b\), as the factor \(e^{-\lvert b_\parallel\rvert^2/4s}\) of the frozen kernel suggests for \(\lvert b\rvert\Lambda\ll1\), the product grows as \(s^{2/n-2}\), and its integral outside the window is of relative order \(\lvert b\rvert\Lambda\ln(\rho/\lvert b\rvert)\) for \(n=2\) and
\[
  (\lvert b\rvert\Lambda)^{4/n-1}(\Lambda\rho)^{1-2/n}
\]
for \(n=3,4\), with \(\rho\) the radius of curvature of \(\partial R\) along \(b\) at \(\mathcal T\); for \(n=4\) it does not tend to zero with \(\lvert b\rvert\).
In these estimates \(\omega\) enters near \(\mathcal T\) only through the bounded terms, with a density integrable at \(\mathcal T\) for the entropy and for \(n=2,3,4\), so the tangency points add no dependence on \(\omega\) beyond the orders of item~(iv) of the second preceding paragraph; the terms that grow at \(\mathcal T\) depend on \(R\) alone.

These are exact identities and a symbolic expansion on each line in (i), exact statements in (ii), a uniform expansion with quadrature computations in (iii), and in (iv) an exact operator statement and consequences under the inputs named there, with estimates for \(n=2,3,4\) under the transfer of the moment to oblique \(b\).
They do not compute the kernel on the pairs of the window, the moment of \(K_n\) for oblique \(b\), or the terms that depend on \(R\) alone near \(\mathcal T\) for \(n=3,4\), treat points of \(\mathcal T\) where the curvature of \(\partial R\) along \(b_J\) vanishes, construct the state \(\omega_\epsilon\), treat several Fourier components or orders beyond the first, the electric centre or a gauge-invariant subalgebra, identify the regions with diamonds without Assumption~\ref{ass:emergent-op}, derive the dictionary assumption, and close nothing in Problem~A.
```

**Stale passages elsewhere.** None are edited. Several earlier closers list tangency as untreated:
- 209's closer "bound the remainder in (iv) uniformly or near the tangency points";
- 210's closer "They do not treat the points where b is tangent";
- 211's closer;
- 212's closer "the points where b is tangent ..., the weight kappa without a cutoff there".

These remain true as statements of what those paragraphs do. The new paragraph supplements them; per the item 209-212
house style, each paragraph's closer scopes that paragraph only. A later batch correction could append "(see the
following paragraphs)", but none is proposed here.

`\ref` used: `ass:emergent-op`, verified with label_index (defined at ch08 L288). No new label is added and no
citation is added.

## Verification scripts

Folder: `proposals/299-a-tangency-HT/`.

| File | sha1 | What it does |
|---|---|---|
| `verify_299.py` | a03d01b177b74002cad9b39e63353ca4ed492db4 | Tiers A-F, described below. |
| `verify_299.out` | 4625f94d... | Default-set output: 0 FAIL. |
| `verify_299_offdef.out` | c28a07a0... | Off-default output: 0 FAIL. |
| `make_payload_r1.py` | 27e04521... | Generator: pins PRE, runs the kit guards plus extra guards, splices. |
| `make_payload_r1.out` | | Generator output. |
| `cert-r1.log` | | Out-of-repo compile certificate. |

Tiers of `verify_299.py`:
- **A** symbolic: the per-line lemma.
- **B** resolution-controlled quadrature of the pairing in 2-D and 3-D, the profile difference, per-line and slab
  bounds.
- **C** teeth.
- **D** L^p and sup of kappa.
- **E** the lead's numbers.
- **F** the odd boundary weight.

**Reproduction pack** (run from the repository root; each run takes well under 10 minutes):

```
python proposals/299-a-tangency-HT/verify_299.py            > verify_299.out        # expect SUMMARY: 0 FAIL
python proposals/299-a-tangency-HT/verify_299.py --offdef   > verify_299_offdef.out # expect SUMMARY: 0 FAIL
python proposals/299-a-tangency-HT/make_payload_r1.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/299-a-tangency-HT/appH-microscopic-proofs-spliced-r1.tex --probe "The points where"
```

Expected invariants:
- A: `H/eps = 2*g0 + eps*(0) + eps^2*(2*(f0**2*g2 + 2*f0*f1*g1 + 2*f0*f2*g0 + f1**2*g0)/3)`, and A4 max ratio 0.4250.
- B1 E/b^2 = -0.67685, -0.69473, -0.69930, -0.70045 at |b| = 0.2, 0.1, 0.05, 0.025; slope 1.984; O(|b|)/|L| 2.1e-05.
- B9 (3-D) slope 2.005.
- Off-default pairing slopes in [1.969, 1.988]; B9o slope 1.976.
- C1: O(|b|)/|L| 0.761. C2: 0.079. C3: I = -0.00001 vs L = -0.44469.
- D1 exponents 0.0000, -0.5000, -1.0000. D2 exponent -1.0000.
- E1 0.2500 x5. E2 exponent -1.998.
- F1 max deviation 0.019.

Kit lines from `make_payload_r1.out`:
- `payload guards: CLEAN`, with all 24 CTRL-FIRED (bom ... token-count:\ref);
- `backslash-survival: CLEAN` / `CTRL-FIRED backslash-survival`; `CTRL-FIRED escape-prone`;
- `CTRL-FIRED status-tokens`, `CTRL-FIRED credit-tokens`, `CTRL-FIRED number-provenance` (numbers 0, 1, 2, 3, 4,
  1.96, 2.01, and the 12/14 that come from \tfrac);
- slope-range guard: n = 13, min 1.960, max 2.005, `CTRL-FIRED slope-range`;
- `CTRL-FIRED anchor-uniqueness`, `CTRL-FIRED anchor-context`.

Byte line:
`PRE 29d16eee.../1699077`, `INS 06c2acb7.../9246`, `POST c7104d63ed27fed4b9342241f6d37f0b49f23bc6 1708323 B`,
insertion at line 2904.

**CERT** (`cert-r1.log`):
- pdflatex, bibtex, pdflatex, pdflatex: rc = [0, 0, 0, 0];
- 0 undefined citations, 0 undefined references, 0 multiply defined;
- `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`;
- 682 pages; probe found once;
- `git diff --check` rc = 0, control FIRED;
- scratch removed; **CERT PASS**.

## Decisions Taken

- **Which coordinates to use at T.** I used transverse lines (U as the coordinate on lines orthogonal to b), not
  the boundary (z,tau) parametrisation of 209 and 210.
  - Reason: in these coordinates the measure kappa dz is regular through T, so the pairing statement becomes
    exact-uniform. The (z,tau) parametrisation degenerates in a window of width ~|b|.
  - Rejected: a regulated (z,tau) treatment with a cutoff at s ~ |b|, which reintroduces an artificial scale.
- **Scope of the replica-data claims.**
  - Stated as derived-conditional: the entropy, and n = 2 for the window bound.
  - Stated as estimates: n = 2, 3, 4 outside the window, explicitly conditioned on transferring 211's normal-b
    moment to oblique b.
  - Rejected: presenting the n = 4 non-vanishing as an established obstruction. It rests on that transfer.
- **Separating omega-dependence from R-only terms.** I split the near-T terms into omega-dependent ones and R-only
  ones because target O1-a is omega-independence. That separation yields the positive statement that T adds no
  omega-dependence beyond 211's orders.
- **Where the lead is credited.** The lead is credited in this proposal only. The payload's token guard rejects
  "visual", "swarm", "lead" and "figure".
- **No edits to earlier closers.** I did not edit the closers of 209-212 (smallest change). The new paragraph is
  self-scoped.

## Milestone assessment

Routine. The 209 (iv) support hypothesis is removed, a genuine derivation-grade sub-lemma that discharges one input
(H_T) in its pairing form. But no critical-path step is derived from the matrix theory, and Problem A remains OPEN.
No MILESTONE.md trigger applies.

## Status-label recommendation

Current critical-path list, from ch17 `sec:ch17-done` and the appH ledger labels: A, B, C, D1, E, F, G-derived, N.
Affected labels: none. Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

Toward the original target (A item of ch17), unchanged: route (a) or (b); the A Missing step.

For this edge, with avenues ranked derivation-first:
1. **Compute the oblique-pair moment of K_n in the frozen cone for n = 2, 3, 4** (cone x plane with b_par != 0, the
   211 machinery). This decides whether the near-T R-only growth s^(2/n-2) holds, and so whether n = 3, 4 obstruct
   the identification with 1_{R_eps}(J). This edge yields positive data either way.
2. **Kernel of 1_R(J) on the window pairs** in the osculating-paraboloid frozen model, replacing the crude Lambda^3
   bound. This would sharpen the window to (|b|Lambda)^2-type for the entropy.
3. **Route O1-a through omega-independence only.** The R-only near-T terms are independent of omega, so the target
   claim needs only C13. The open part is the transfer in avenue 1, for n >= 2.
4. **Degenerate tangency.** Points of T with vanishing normal curvature along b_J, such as inflection lines: the
   per-line lemma still applies, but the L^p and window claims change. This avenue is likely to give a bounded
   variant, so it sits at the bottom.

Upstream: none. This edge is internal to chain 4. What transfers: the transverse-line form applies verbatim to any
weight of the form ratio-of-segment-averages, for example the cut-change weights of later several-mode or
second-order work.

## Special instructions for the gatekeeper

- **Re-derive** the midpoint identities and the per-line lemma (A). The key fact is that the eps^1 coefficient
  vanishes and f0 appears only polynomially. Check that ∫kappa F dl = G̃0/2, including the sign: the leading term
  carries -(zeta.n).
- **Probe the uniformity claim.** Run `verify_299.py` at values off both sets, for example other ellipse ratios,
  b angles, sigma, and phi/psi centres away from T. The E/b^2 sequences should converge and the O(|b|) coefficient
  should stay below about 1e-3 |L|.
- **Must not be asserted:**
  - that H_T holds for Renyi n = 3, 4 in the identification with 1_{R_eps}(J);
  - that the n = 4 growth is established (it is an estimate under the moment transfer);
  - that anything in Problem A is closed.
- **Paragraph-order cross-references.** In the new paragraph, the fourth preceding = 209, the third = 210, the
  second = 211, the preceding = 212. Check each "item (x) of the k-th preceding paragraph".
- **F1** verifies the odd weight only on the convex ellipse and with the tanhQ profile. The formula in the payload
  is written with the signed derivative b_par.d(b.n), so it covers concave parts by sign. The concave case is not
  numerically tested.
- **211 (iv) Phi(V).** The entropy moment uses 211 (iv)'s printed Phi(V) moment, divided by |b.n|. V is 211's
  notation: |b|^2 Lambda^2/4.
