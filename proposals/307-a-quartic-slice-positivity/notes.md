# 307 notes (progress journal)

## 2026-12-27 start
- PRE appH: decfa75a5483b5e92ddf2d13548afbfe735cafbd / 1746776 (matches pin). Anchor at L3195 (Missing step after item 219 paragraph L3148).
- Read: ledger 215-219, 306 r2 proposal + review r2, appH L3108-3147 (item 217), L3195-3230 (Missing step), Renyi paragraph L6254ff, ch03 L130-215.

## Plan (derived)
T1 exact symmetrization lemma: for any measure mu invariant under the inner pi-rotation R about the edge,
   slice functionals F (data on x^2=0): RF = sigma1 F (sigma1: x^1 -> 2a-x^1), so
   <conj(RF_i) F_j>_mu = <conj(sigma1 F_i) F_j>_{mu_s}, mu_s = (mu + sigma1^* mu)/2.
   Quartic: mu_s = e^{-V_e} cosh(V_o) mu_0; first order only V_e.
T2 V_o vanishes on the (1,2)-sector (2D: sigma is anti-automorphism, comm. square invariant).
T3 two-point, one-loop tadpole of the comm. square: M = 2c_inf - 2 K', K'(w) = Ctilde(Theta^{-1} w)/(...) >= 0,
   Ctilde(Theta^{-1}w) = 1/(|w|_delta^2 + m^2). Cross-edge part of positive type iff RP kernel: m=0 yes
   (4D massless covariance), m>0 no (log-concave e^{-k sqrt(s^2+m^2)} not CM; Widder). Resummed Gaussian.
T4 four-point vertex: first-order null-vector test (Markov OS null space E[F|edge]=0), product Dirichlet legs.
   Numerics: fuzzy torus, seam bond cut, exact R and sigma symmetries.

## Findings so far (explore_ft.py, fuzzy torus, seam-cut lattice Gaussian, exact R/sigma1/sigma2)
- Weyl phase must be w^{-h k1 k2} (h=(N+1)/2) for real symbol -> Hermitian; then R = parity conj (inner), sigma2 = transpose, sigma1 = P transpose P (all ~1e-15).
- Four-leg first-order Gram on OS-null product vectors u_D(f)v_D(h) (Dirichlet legs) is INDEFINITE:
  N=21/31/41, m=1 (theta=1 units), rho-even near family: min/max = -5.6e-4/8.2e-4, -4.7e-4/7.9e-4, -2.1e-4/4.9e-4 (36,34,37 neg of 81).
  ray-only sources (x2=0): N=31: -5.5e-6 / 4.3e-4 (3 neg of 9). far family (2..3 from edge): -5.7e-4/3.1e-3.
  local control (site-local u^2 v^2): exactly 0. null check exactly 0.
- Interpretation: rotation positivity fails at first order on rho-even functionals of the closed half-space x1>=a
  (contains OS-null vectors via edge-hyperplane data); strict slice class has no null vectors -> not decided.
- Two-point tadpole (analytic): cross kernel K'(w) ~ 1/(|w|_delta^2+m^2): m=0 RP (4D massless covariance), m>0 not.

## 2026-12-27 later
- verify_307.py written: defaults 54/54 ALL PASS, offdef 50/50 ALL PASS (~7 s each). A6 teeth: shear is SL(2,Z) automorphism -> replaced by dilation x1->2x1 (non-symplectic), A7 shear control.
- Ratios off-slice: -0.72,-0.61,-0.22(far-even),-0.47(near non-even),-0.67,-0.52,-0.63; on slice -0.013,-0.083. neg fraction 1/9..0.46.
- payload_src_appH_r1.tex drafted (LF). Next: generator make_payload_r1.py, cert, proposal-r1.md.
- Generator rc 0: INS 934d78fe1c4eebdcd80a1edefaaacf42ee151422 / 8039 B, POST 845ff9158cfaf1c1ceb8eb0128fd81be971143e6 / 1754815 B. CERT PASS 0 overfull, 696 pages.
- Next: proposal-r1.md.
- proposal-r1.md written; fixed avenue-2 text and CTRL breakdown (24 kit+4+1+2+14=45).

## 2026-12-27 r2 (review-r1 AWRR: F1 major, F2-5 minor)
- edit_src_r2.py: 6 verbatim edits, each exactly once -> payload_src_appH_r2.tex 8349 B. No error found in review snippets.
- onslice_r2.py reproduces gatekeeper on-slice runs (m=1): near-ray -0.0032/-0.0048/-0.013/-0.028/-0.034 (N=21..51); far-ray N=41 -0.0033; N=21 L=2 -0.167 (4 products, outside stated class).
- make_payload_r2.py rc0, 49 CTRL-FIRED, 0 DEAD; varrho pin 12. INS cfe59df7.../8392, POST fa696703.../1755168. CERT PASS 0 overfull, 696 pp.
- proposal-r2.md written; avenue 6 dropped; reviewer ranked relaxations adopted.
