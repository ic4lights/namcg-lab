# TARGET 167 - A.map.rank4-products-remainder-bound (chain 4, rank 4, first genuine attempt)

Edge: `A.map.rank4-products-remainder-bound`, named by review-166-r2 Scope, ranked avenue (1):
"bounding the products remainder via the recorded N_0,N_1 components (the Q_*-side excess term
is exactly that content)". frontier.yaml state: untried, prior_attempts [], rank_reason: first
dispatchable post-91, derivation-grade under rule 1 (supplies product-level error control of the
kind input route (c) of the 145 packaging consumes). Gating-first (ch17 L671-676): this edge
attacks the Problem A error-control route itself, not a downstream problem.

Target (verbatim task): bound the products remainder of the chart-vs-frozen Moyal comparison via
the recorded N_0, N_1 components, on the recorded A_{4,12} stationary background (appH sec:status-A).
Exact closed form preferred over order bound; hypothesis class stated precisely if only a bound.

## Recorded inputs (read live, digest + targeted reads)
- appH L190-208: exact split X_k = Y_k + N_k, Y_k = W(aff_k), N_k = W(q_k), q_0 = -l v_zeta.v_p,
  q_1 = l (v_zeta x v_p), q_2 = q_3 = 0; [Y_k,Y_l] = i Theta_kl(x_*); model-window HS identity
  ||W(a)||^2_HS = (2 pi)^-2 int_W |a|^2; model window |v_zeta| <= s/l, |v_p| <= t/r_*.
- appH POST L644-676 (item 166, ordinal 91): Q_*(h) = W(h(x_* + Dx(y_*)(y-y_*))) represents the
  constant-Theta(x_*) Moyal product exactly at all orders; defect identity delta_kl =
  S_kl + (i/2)(Theta_kl(x)-Theta_kl(x_*)), S = l^2 diag(1/2,-1/2,0,0); closed norms
  l^2 s^2 t^2/(16 r_*^2) [(0,0)], s^4 t^2/(64 r_*^2) [(0,2)], relative defect l^4/t^2.
- review-166-r1 finding 1: Q vs Q_* must not be interchanged. The Q_*-side excess symbol is
  2(x_0 o aff)q_0 + q_0^2; full Q_*-side defect symbol for (0,0): 2 aff_0 q_0 + q_0^2 + l^2/2;
  gatekeeper closed form s^2 t^2(6 l^4 r^4 + 3 l^2 r^2 s^2 t^2 + s^2 t^4(4 r^2 + s^2))/(96 l^2 r^6),
  value 657/16 at l=1, r_*=2, s=2, t=3 (p_*=0, x_*_0=0); Q-side value 9/16.
- Constraint records: post-composition blindness (review-152-r1) respected; no selection claim;
  no identification with H_D / U_ent; Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Landing plan
One paragraph inserted BEFORE the unique anchor = the first two lines of the integrated 166
paragraph (live byte 83,336, count 1, CRLFCRLF-preceded, PRE sha1 db4ea3286cc37f0630ecaad74741e53521058c73
/ 1,039,156 B, re-verified from live bytes 2026-12-04). Payload ASCII, CRLF, no BOM, no new
labels/refs beyond verified `\ref{ass:dictionary}`; no Status/Priority/Completion tokens;
right-margin discipline (displays for long formulas).
