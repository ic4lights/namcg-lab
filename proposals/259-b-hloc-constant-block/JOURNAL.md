# JOURNAL 259-b-hloc-constant-block (round 1)

## Checkpoint 1 (2026-12-22)
- Read: digest (CURRENT), appH L2196-3030 (B entry, items 252-258), L3399-3420 (F-gate), L3463-3480 (replica cone coeff),
  L3948 (FU-1 sentence), L4140-4150 (locality assumption, jumping coefficients), ch17 L650-712, ledger ##257/##258,
  review-258-r2, scout 20261221-2249 T1/T4.
- PRE appH sha1 d7bb58c25fa587bd7c9a46f5735d19cff76e58ee ; bib 512f1c1d1c5cf7470142920e3db3db9e0f2f9619 (verified).
- Plan: (1) literature check for an edge heat-trace theorem (Mazzeo-Vertman / Bruning-Seeley) and its hypotheses;
  (2) self-contained derivation: localisation + Fermi coords + Duhamel about C_n x R^2; first order odd under the
  normal reflection -> no s^{-1/2}; (3) numerics: 3D? (cover of R^3 branched along circle is expensive) -> use 2D analogue
  with codim-2 surface = ... ; decide later.

## Checkpoint 2
- Literature: Mazzeo-Vertman arXiv:1103.0448 (Adv. Math. 231 (2012)) read via ar5iv: Thm 1.3 / Thm 4.2 heat-trace
  expansion sum A_l t^{l-m/2} + C_l t^{(l-b)/2} + G_l t^{(l-b)/2} log t (l+m-b even) for compact simple edge space,
  asymptotically admissible metric (g = g0 + h, |h|_{g0} -> 0), Friedrichs extension, all form degrees.
  Sec.4: coefficients "involve local quantities on the edge B ... global quantities over F". Fursaev 9405143 /
  Solodukhin 3.5 need rotational isometry (Sigma totally geodesic) -> do NOT apply to curved dD.
- Analytic: cone (angle 2 pi n, real n>1/2) relative diagonal kernel
  K_n-K_0 = -(1/(4 pi^2 n s)) int_0^inf e^{-z(1+cosh t)} sin(pi/n)/(cosh(t/n)-cos(pi/n)) dt, z=r^2/2s.
  moments m_p(n) = -(Gamma(1+p/2)/4pi) int_0^inf sin(pi/n) cosh^{-2-p}(t/2)/(cosh(t/n)-cos(pi/n)) dt.
  m_0 = (1/12)(1/n-n) (numerically exact). n=2: m_1=-1/(6 sqrt pi), m_{-1}=-1/(2 sqrt pi).
  2D isotropic kink k|y|: dC = -(k/pi)(m_{-1}-m_1) s^{1/2} = 0.0599 sqrt(s) at n=2 (257 FEM T1: 0.060-0.069).
  Diffeo identity (x -> x + eps y|y|/2 yhat isospectral) => q := int r Q = (3/2) m_1 (to verify).
  4D kink functional per unit area: dC*4pi*s^{1/2} = (m1/pi)(alpha - trB_t) - (m_{-1}-m1)/(2pi)(Byy+Bww) - (m1/2pi)(Byy-Bww).
- Plan scripts: verify_259_moments.py, fem_kink_259.py, fem_circle_259.py.

## Checkpoint 3
- verify_259_moments.py ALL PASS (A..F, CTRL-Q, CTRL-A fired). Closed forms: m_p'(1) = -(Gamma(1+p/2)/4) int cosh^{-4-p};
  m_0'(1)=-1/6, m_1'(1)=-3pi^{3/2}/128, m_{-1}'(1)=-pi^{3/2}/16. q = 3m_1/2 (diffeo identity) to 3e-8.
  Geometric kink functional (per unit area, x 4 pi s^{1/2}): -(m_{-1}/pi) kappa_sigma + ((2m_1-m_{-1})/pi) trk_t - (2m_1/pi) k_ww,
  doubled g_ij = delta + 2|y| k_ij, sigma = ln(rho/sqrt g) kink kappa_sigma.
  S_Lambda/Lambda per area = -kappa_sigma/(64 sqrt pi) - trk_t/(256 sqrt pi) - 3k_ww/(256 sqrt pi);
  ball: -(sqrt pi/16) l^2 kappa_sigma - (5 sqrt pi/192) l^2 trk + O(l^4)   [per Laplace-type component, w=1, tr I=1].
- fem_kink_259.py (NR44) ALL PASS: ISO .064-.071 vs .0599; WGT .028-.030 vs .0299; BYY .047-.0505 vs .0449; DIF~0; SMO 0.
- running: verify_259_slice.py (trK on item-256 class), fem_circle_259.py (3D circle).

## Checkpoint 4
- verify_259_slice.py ALL PASS: deg3 tau=0,J=0 space dim 103, dK on slice != 0 (example -9/2); P-invariant control dK=0.
- fem_circle_259.py (NR32) ALL PASS: circle D/sqrt s ~ -0.032 const (no s^0); tooth -0.200..-0.206 vs -0.2155.
- payload_src_r1.tex written; gen_payload_259.py: guards CLEAN, all CTRL FIRED; POST a601d6e7...(1,469,957 B);
  bib POST 184f5bf7... (43,674 B); citecheck MazzeoVertman2012 VERIFIED; CERT PASS (609 pp, 0 undef, overfull 0).
- check_quoted_259.py ALL OK.  Remaining: kink nr56 refinement output; write proposal-r1.md.

## Checkpoint 5
- payload wording: frozen-model value cited to "flat-cone term of the paragraph on the replica cone coefficient".
- FINAL r1 artifacts: payload_src_r1.tex b0962944..., payload_r1_crlf.tex 463422b9... (8,913 B, 104 CRLF),
  appH POST 5f611494... (1,469,939 B), bib POST 184f5bf7... (43,674 B); CERT PASS (609 pp); QUOTE-CHECK ALL OK; 55 FIRED 0 DEAD.
- Next: proposal-r1.md; append n3 / nr56 outputs when background chain bd0gzq6v1 ends.

## Checkpoint 6 (final r1)
- n3 circle ALL PASS; nr44 circle ALL PASS; kink nr56 ALL PASS; richardson_259.py: ISO/BYY extrapolated within 0.8%.
- proposal-r1.md written (payload embedded verbatim, addendum filled); check_quoted_259.py ALL OK incl. addendum tokens.
- Live appH/bib unchanged (d7bb58c2 / 512f1c1d). Round 1 complete.

## Round 2 (2026-12-22)
- review-r1: ACCEPT WITH REQUIRED REVISIONS, M2. Applied (a), (a') [included], (b), (c), (d) verbatim; F5 prose fix.
- PRE re-hashed d7bb58c2 / 512f1c1d. payload_src_r2.tex df800a37 -> payload_r2_crlf.tex 954b1e50 (9,590 B, 111 CRLF);
  E2 NEW 482 B 0531c420; appH POST dbfa6d12 (1,470,640 B); bib POST 184f5bf7 (43,674 B) unchanged.
- gen_payload_259_r2.py: 58 FIRED 0 DEAD; CERT PASS (609 pp, 0 undef, overfull 0); citecheck VERIFIED;
  check_quoted_259_r2 ALL OK. proposal-r2.md written.
