# Item 211 journal (B.nonblock-h2-mixed-firstvar, round 1)

## 2026-12-13 start
- PRE live appH sha1 b866cbb4acd54416dc0033e81e6f5e2d98f4e978, 1,267,609 B (verified). DIGEST CURRENT (dirty tree).
- Read: digest; appH Problem B ledger + Missing step (L2090-2125); 165 paragraph (L2552-2579), 2581/2603/2616/2643
  paragraphs, 2652 (165 Sigma-data), 2659 (207 sector mixtures), 2707 Nearest; Lambda^2 paragraph L2355-2380;
  content-dependence L2305-2323; Presentation A L4790+ and X-as-torsion L4988-4993; ch17 L121-137, L647-676, L707.
- Reviews: 207-r2 (avenue 1), 165-r2 (avenue (ii)); frontier edge entry (pointer only); ledger ## 207.
- 207 V5 off-class control (Q += x3/5) gives D[X] = -4 b3/(5 b0): matches the analytic formula below.

## Analytic plan
- Direction: omega_t = omega_bar + t d(varpi), closed for all t (Poisson for all t; no block path reused).
- delta rho = 0 pointwise: b d.omega_12 + F d.omega_34 = 0.
- Claim X: D[sqrt(G_Sigma) X] depends only on d.omega_34|Sigma (any delta omega), = 2 dlnb . d(delta a / b^2).
- Claim E: D[sqrt(G_Sigma) E_s] = -4F'F^-3 da + (1/4) dlnb.d(da/b^2) - (1/2)F^-2 (d_4 d3b - d_3 d4b),
  d_g = sum_i d_i d.omega_{i g}|Sigma (free).
- Next: verify with exact jets (random rationals + symbolic), controls.
