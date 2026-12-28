# 308 notes (progress journal)

## 2026-12-27 start
- Read 307 notes, review-r3, proposal-r3 (Tier 1-3, four-leg mechanism, tadpole kernel k = kappa Ctilde(Theta^{-1}w)).
- Plan: strict slice chaos-1 (two-point) analysis exactly via Bernstein (exponential convexity) criterion per transverse q:
  slice form = int d^2q int int conj f_q(s) f_q(t) w_q(s+t), w_q = 2D radial transform of W(P^2,q); positive iff
  w_q = Laplace of positive measure nu_q (Bernstein). G0: nu0 = Abel(delta at omega_q) supported on [omega_q,inf).
- Key: ktilde(p) ~ m K1(m|p|)/|p| = 1/|p|^2 - m int J1(m tau)/(tau^2+|p|^2) dtau : continuum with sign of J1 starts at t0=|q| < omega_q.
  => (a) no uniform C (mass shift elementary instance; threshold); (b) first-order nonplanar Laplace density -> -inf at omega^- iff J1(m^2/theta1)>0;
  (c) resummed one-loop propagator has physical-sheet complex pole pair iff sigma(omega)>0 -> slice positivity fails (resummed).
- probes (deleted, superseded by verify_308.py): phi identity mK1(m sqrt s)/sqrt s = 1/s - m int J1(m tau)/(tau^2+s) OK to 1e-17;
  Im phi(-tau^2+i0) = pi m J1(m tau)/(2 tau) OK; physical-sheet zero of D in upper half plane: count 1 for J1>0 cases, 0 for m tau=5 (J1<0).
- NOTE q=0 has IR tachyon (phi(z)~1/z => real zero z>0); theorem restricted to |q| above IR scale where D>0 on [0,inf).
- m=0 (physical, matrix coordinates massless): resummed W = x/(th1^2 (x-x+)(x-x-)), x=z+q^2: two real poles, positive residues,
  slice-positive iff x+ < q^2 (IR condition). Positive output.
- Next: verify_308.py sections A-F, then payload.
- verify_308.py written (A-F); default run launched in background (tee verify_308.out). bernstein.bib: citecheck VERIFIED (doi 10.1007/BF02592679);
  section-level support (exponential convexity, sec.15) only via secondary sources -> "not independently verified".
- payload_src_appH_r1.tex drafted + wording edits (mu^2 absorbs c; first order about Gaussian with mu^2; fixed q, small eps).
- verify_308.py: default ALL PASS 29/29, CTRL 11/11 (~21 s); --offdef ALL PASS 27/27, CTRL 11/11. Outputs verify_308.out / verify_308_offdef.out.
  (first run lost: block-buffered stdout + slow quadosc C2 -> replaced by Schwinger-form check; always run with python -u, no pipes.)
- Next: make_payload_r1.py (payload_kit), cert, proposal-r1.md.
- make_payload_r1.py rc0: INS 0443bed06d7d370a2f1689f2ba5e283386d405e6/7690 CRLF=50; POST 20b162e9c57c760ba15da18c042d6320f3aa7e2d/1754466; BIB POST 3bff0b6c.../46560; 54 CTRL-FIRED lines, 0 DEAD. Next: cert.
- CERT PASS rc[0,0,0,0], 0 undefined, 0 overfull, 696 pp, probe 1. Next: proposal-r1.md.
- proposal-r1.md written; latex block checked identical to payload_src. DONE r1.
