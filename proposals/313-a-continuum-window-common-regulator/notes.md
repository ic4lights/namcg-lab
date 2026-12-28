# 313 notes (researcher, round 1)

- PRE re-hash 2026-12-28: appH 8869d13d2e836d4040e0dabbedf4f9289af40ea5 / 1769625 (= pin). DIGEST CURRENT (vacuous on dirty tree; read passages directly).
- Read: appH 3117-3330 (items 217-223 + Missing step), 7919-7945 (status-D one-loop paragraph), 312 review-r1 (avenues), 311 sme-consult, 312 verify script, ledger 216-223.
- IKKT text (scratchpad p1/ikkt.txt from 311 SME): (3.14) fermion term = 1/4 Tr log((P^2 + i/2 F.sigma)(1+G11)/2) i.e. modulus regulated through the SQUARE;
  (A.17) W = ... + i delta (anomaly/phase term); (A.18)-(A.20): delta = 0 if F=0 or if P_i = 0 in one direction (reflection argument).
- Plan: proper-time common regulator Phi_eps(H_i); per-t Duhamel identity d2 Tr e^{-tH_i} = d_i tau1(t) + 4 k_i tau2(t); species sum c0 tau1 + 4 c2 tau2.
- verify_313.py: default 59 PASS + 13 TOOTH-FIRED, ALL PASS; --offdef 59 PASS + 13 TOOTH-FIRED, ALL PASS.
  Debug lessons: N=2,3 IKKT Pfaffian is REAL for every config (phase test vacuous there) -> use N=4 (default) / N=5 (offdef);
  exponent test uses parity projection in lambda; det overflows at N=5 -> slogdet form.
- Closed forms per unit symbol volume (transverse plane wave A_5 = alpha e_p + cc):
  tau1(t) = -|alpha|^2 (1-e^{-|p|^2/4t}) / (2 pi^2 t th1^2 th2^2)
  tau2(t) = -|alpha|^2 |Theta p|^2 (1-e^{-|p|^2/4t}) J(t) / (4 pi^2 th1^2 th2^2),  J = int_0^1 e^{-t s(1-s)|Theta p|^2} ds
  d2G_i = -1/2 int_eps^oo dt/t e^{-t vs} [d_i tau1 + 4 k_i tau2]
- Proper-time regulated v covariance at Theta p = (1-e^{-a s})/(4 pi^2 s), a = 1/(4 eps): EXACTLY item 221's heat-kernel cut-off class.
  => item 221 no-go applies to the bosonic v-contraction alone under this regulator; with IKKT content the self-energy is identically 0.
- beta-function consistency (notes only, not claimed): b = -(c0/6 + 2 c2) reproduces 11/3 (D=4,s=0), 3 (4,4), 2 (6,8), 0 (10,16).
- Payload r1: payload_src_r1.tex -> INS 1990be8f342c547896d1f45071101bf8ef9560fe / 8204 B (43 CRLF); POST appH fe1e610f2797714de92e5420685b9add9079acb2 / 1777829.
  Cert PASS: rc [0,0,0,0], 0 undefined/multiply, Overfull 0 (>2pt 0), 702 pages, both probes 1.
- Notation choices: t_0 (not epsilon: item 219's epsilon is a coupling), r Duhamel parameter (s is spinor count), beta_j PV coefficients (c_j clashes with c_0,c_2).
- proposal-r1.md written; latex block checked identical to payload_src_r1.tex.
