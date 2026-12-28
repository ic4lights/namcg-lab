# 309 notes (progress journal)

## 2026-12-28 start
- Read: ledger 216-220 + 307 STALLED; appH L3100-3260 (items 217-220 paragraphs + Missing step); 308 review-r3, notes, proposal-r2 (math).
- PRE pin re-hashed: appH bbe1824ddc10b4cbc24a05b9b845af2fa997821b / 1754872 OK. DIGEST CURRENT (vacuous on dirty tree).
- Setup (odd-N clock-shift fuzzy torus T^2_N x T^2_N, e_p, p in Z_N^4, twisted phase w^{sigma(k,p)} unit):
  D_N(p) = Lam(p) + eps*(G(0)-G(p)),  Lam(p)=sum_mu kappa_mu 4 sin^2(pi p_mu/N), G = lattice Green fn of Lam (zero mode removed),
  eps = 2 lambda N^4, lambda = g^2/N^2. M_N = eps(G(0)-G(p)) >= 0 (E[ad_v^2], ad_v Hermitian), =0 iff p=0.
  Position space: nonplanar part = ferromagnetic long-range couplings J(z) = 1/Lam(z) (UV/IR mixing: coupling at
  separation z = v-propagator at momentum z).
- Plan: (A) direct time-zero Hankel test w_q(s+t), s,t in 1..n; (B) sufficient: action split A+thetaA-C with cross
  kernel J(s+t, z_perp) PSD per p_perp (FILS-type criterion). Teeth: replace G(0) by smaller c' (finite c) -> fail small q.
- explore.py / explore2.py (double): tz Hankel (s,t in 1..n, q fixed, q=0 on mean-zero data) POSITIVE for N=5..13, all lam tested;
  per-(p2,q) Hankel (= full x1-reflection RP for all x2 data) FAILS only in sector p_perp=(0,0,0) for N>=9/11 (lam>0);
  FILS cross-kernel sufficient criterion [J(s+t,z_perp)] PSD per p_perp: FAILS for N>=9 -> no action-split proof.
  TOOTH: Gaussian-shaped J (M>=0, D>0) -> tz FAILS (-0.018..-0.026). So M>=0 alone is not the mechanism.
- mpcheck.py (mpmath, reduced cos-transform): reproduces double at N=9; tz ALLPOS at N=13,15,17 (lam 0.01), N=21 (1e-5,k34=.4).
- Continuum insight: if regulated C(s), s=|Theta p|^2, is Stieltjes and c=C(0), then h=c-C is complete Bernstein (CBF),
  D CBF in P^2, 1/D Stieltjes -> tz form >=0 for ALL q. Heat-kernel cutoff C=(1-e^{-as})/s is entire -> D has infinitely many
  nonreal zeros (Hadamard; <=3 real zeros by Rolle) -> fails at every q (308 analyticity argument).
- explore3.py: cross kernel fails in MANY low p_perp sectors (not only 0) for N>=11 -> FILS route dead.
- DECISION: headline = (T1) finite-N exact M_N=2lam(G(0)-G(p))>=0, D>=Lam, no x+ pole any q; sum rule M(e_mu)=2lam(N^4-1)/8 (isotropic);
  (T1) continuum CBF lemma: consistent Stieltjes-in-|Theta p|^2 regulator => tz form >=0 every q; heat-kernel regulator fails every q
  (Hadamard+Rolle+308 analyticity); C_a=1/(s+a^2) explicit interlacing.
  (T3) finite-N tz positivity on computed families (mp); per-sector p_perp=0 full-RP failure; Gaussian-J tooth; counterterm tooth.
  (T1/T3) N->inf fixed theta: planar 2lam G(0) ~ 2E W4, nonplanar ~ E/(2pi^2 |p|^2) -> ratio ~ N: ultralocal; counterterm -> D_ren(e1)->-2E(W4-1/8)<0.
- Next: verify_309.py sections A-H.
- verify_309.py DONE: default ALL PASS 44/44 CTRL 7/7; --offdef ALL PASS 35/35 CTRL 5/5 (outputs verify_309.out / _offdef.out).
  Fixes: A clock-shift order w^{-h ab} (Cl Sh = w Sh Cl); D in mp (double hit -1e-16 floor at N=15); F2 lam_ct=10/N^4.
  Note offdef F3: full-RP also negative in sectors (1,0,0),(0,1,0) for k=(0.7,1.9) -> say "low transverse sectors incl. p_perp=0".
- Next: literature check (FILS 1978 long-range RP; Watson 4D; SSV CBF/Stieltjes theorem; AMNS fuzzy torus; Minwalla-VanRaamsdonk-Seiberg UV/IR), payload, generator, cert, proposal.
- make_payload_r1.py rc0: INS 40acefae.../7912 CRLF=39; POST 4e16cacd.../1762784; 47 CTRL-FIRED, 0 DEAD. Next: cert.
- CERT PASS rc[0,0,0,0], 0 undef, 0 overfull (max 0pt), 698 pp. appH/bib re-hashed = PRE. Next: proposal-r1.md.
- parity wording refined; regenerated: INS 83a34545.../7947; POST 787879b9.../1762819; 47 FIRED 0 DEAD; CERT PASS 0 overfull 698pp. Next: proposal-r1.md (compose via script embedding payload src).
- !!! FINDING (after r1 draft): q=0 (transverse-constant traceless data) tz form FAILS at finite N for some couplings:
  N=19,21,23 E=10 (k=1,1): -1.1e-9,-1.0e-9,-4.5e-10; N=23 E=1e4: -1.7e-9; N=25 E=10..1e4 (k34=.7): -7e-9..-4.7e-8 (dps100 same);
  N=25 lam=3 / N=27 lam=.002: negative at q=0. q!=0: PSD at all q on full scans N=25 E=10 (k=1), N=27 E=10 (k34=.6).
  N=15 all E positive. Non-monotone in E (N=19-21: E=100,1000 positive). => payload/proposal must be revised (q=0 obstruction).
- proposal-r1.md composed (head+payload src+tail); q=0 finding integrated; verify 46/46 & 38/38; INS a30dafd6/8406; POST 41eef76f/1763278; CERT PASS. N=29 E=3 k.8: q=0 -1.2e-9, q!=0 all pos.
- verify_309.py E2 now 2 precisions all q: 46/46 CTRL 8/8; offdef 38/38 CTRL 6/6; sha1 3d4aa83e. proposal recomposed. DONE r1.
