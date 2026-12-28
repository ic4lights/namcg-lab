# 314 notes (progressive)

## 2026-12-28 start
- PRE appH sha1 030cad22f36e441ad83d24351421df3898d5085e / 1777989 B: MATCHES (sha1 of bytes; git blob hash differs, irrelevant).
- Read: ledger ## 215-224; appH sec:status-A paragraphs L3117-3368 (items 217, 219, 220, 221, 223, 224) in full.
- 307 (stalled, not integrated): symmetrisation lemma (rotation form on rho-even = sigma_1-RP of mu_s) and tree V four-leg
  form on null-vector products indefinite in fuzzy torus. Usable as method only, not citable in text.
- IKKT1997 pdf pp. 11-17 read (rendered): (3.17),(3.24),(3.51),(3.52). (3.51) gives the ordered F^4 structure
  W = -Tr(P^-2 F_mn P^-2 F_nl P^-2 F_lr P^-2 F_rm) - 2 Tr(..F_mn..F_lr..F_mr..F_ln) + 1/2 Tr(..F_mn..F_mn..F_lr..F_lr)
      + 1/4 Tr(..F_mn..F_lr..F_mn..F_lr) + O(F^5), in the expansion where [P,F] is dropped (leading 1/d).
- Chepelev-Tseytlin hep-th/9709087: abstract only (F^4 terms of 1-loop SYM reproduce leading potentials). Body NOT read.

## Plan
1. Reduction: at (10,16), C=0, common cut-off, transverse A: delta(-Box)=0; weighted traces of 1,2,3 generators vanish
   -> order-A^4 term = four-generator term only. Duhamel normalisation t^4/4 int_Delta3.
2. Closed-form plane-wave kernel: 16 sign patterns eps; planar = eps constant; Gaussian K-integral exact.
3. UV finite (integrand ~ t at t->0), IR finite at varsigma=0 generic momenta.
4. Sign on linearly polarised transverse plane waves: strictly negative; tree quartic vanishes there.
5. Positivity: order counting (F^4 at relative g^4, tree four-leg at g^2); rho non-invariance witness; R_pi invariance.

## gens.py (done, output gens.out)
- IKKT (10,16): weighted traces of 1,2,3 generators vanish for all ordered index choices (max 0.0).
  Controls fire: D=6 chiral (s=4) 2-gen 1.5, 3-gen 0.75; D=10 spinor weight -1/4: 2-gen 1.0, 3-gen 0.5.
- -2 * sum_i w_i tr[(S.F1)(S.F2)(S.F3)(S.F4)] == IKKT (3.51) ordered structure after cyclic averaging, ratio 1.000000
  on 3 random quadruples (S.F = sum_{a<b} Sigma^{ab} F_ab). So the commuting limit of my Gamma^(4) is IKKT (3.51) exactly.
- single unit generator: sum w tr Sigma^4 = 3/2.

## kernel.py + checks (done)
- t1.py: simplex volumes exact; n=2 generator term of my machinery == item-224 formula (vector species, t0=0.3, vs=0.2)
  to 10 digits (-0.0269448209 both). Convention: Gamma = 1/2 * (item-224 "second variation").
- t2.py: n=4 Moyal/Gaussian closed form vs brute-force Gauss-Hermite 36^4: rel diff 1e-15.
- t3.py: Duhamel 4th-order coeff = (t^4/4) int_Delta3 (3.5962444 both; without 1/4 off by 4).
- explore1.py: single linearly polarised real wave: Gamma^(4) < 0 at all 16 (theta, p, t0, vs) combos tried, Im ~ 1e-17.
- explore2-4: two-wave (lin/circ), designed orthogonal 3-4 waves, random 3-wave, lattice {a,b,a+b,a-b} 4-wave families:
  Gamma^(4) < 0 on all 40 configs (Im <= 1e-14). No class-wide claim (307 lesson): report on computed families only.
- explore5: W[u o rho] == W(theta1 -> -theta1) != W (rel ~0.5-3%); W[u o R_pi] == W exactly; control with momenta in
  (x1,x2) only: rho-invariant. explore6: rho-difference stable under quadrature m=6..16 (0.1680->0.1695); t0->0 converges
  ~ t0^2 (UV finite).
- Order counting: phi = u/g; tree four-leg first-order chaos-2 term relative O(g^2); Gamma^(4) relative O(g^4).
- Decision: rotation-form positivity of the four-linear form with two legs reflected NOT computed (12-dim integral);
  recorded as the open step. Hermiticity argument for rho kept in proposal only (density step not written out).

## payload r1 (done)
- payload_src_r1.tex; make_payload_r1.py -> INS 60f5d6d6.../5917 B CRLF=35; POST 6a0d91f8efaaba8fe252d66fdf6904b867e0f2c2/1783906 B.
- First cert FAILED (19.2pt overfull: Gamma^(4) display with \qquad F_i definition); moved F_i to text; cert_r1.out PASS:
  rc=[0,0,0,0], 0 undefined, 0 overfull >2pt, 704 pp, 5/5 probes once, diff-check control FIRED.
- verify_314.py ALL PASS default and --offdef.
- Next: proposal-r1.md.

## proposal-r1.md written (done). Package complete for round 1.
