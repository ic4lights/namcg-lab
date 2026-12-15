# Item 217 journal (B.nonblock-h2-dirac-sectors-6-2-os-iparity, round 1)

## 2026-12-14 start
- PRE live appH sha1 a3865d5627f1a11570622a5d6f652ca6f6ad0bd4, 1,317,914 B (verified). DIGEST CURRENT (dirty tree).
- Read: digest; appH B ledger/Missing step L2199-2258; L2346-2356 (fermionic content, fermion gluing);
  L2396-2431 (fixed-state log coefficient, contacts, content dependence: sigma_per/cmp/fs); L2592-2632 (algebra
  replica, Dirac on it); L2690-2760 (P, DtN, pairing; grep); L2840-2929 (items 211 tail, 215, 216, anchor);
  ch17 L115-137, L640-735; ledger ## 215, ## 216; review 216-r2 (full), 216 proposal r1; frontier edge (pointer).

## plan (math)
- Dirac kernel rho gamma^mu Theta^{mu nu} d_nu is Clifford-odd (rank 1), no zeroth order (Yukawa dropped);
  O_f = -(gamma D)^2 is Clifford-even (commutes with gamma^5).
- Lifts of an orthogonal L: S with S^-1 gamma S = sigma L gamma, two solutions (sigma = +-1) differing by gamma^5;
  action-preserving pair (S, sigma S^-1) gives kernel map K -> sigma S^-1 K S; on odd K lift-independent; on even K
  sign-dependent (teeth = mass term). Antilinear lifts: quaternionic B fixes real Clifford elements.
  Adjoint variants: kernel formally anti-self-adjoint (d_nu(rho Theta^{mu nu}) = 0).
- Gluings: Cartesian monodromy scalar +-1 at integer n -> P and R_pi act on cover; less singular extension preserved.
- I lift = gamma^1gamma^2gamma^3gamma^4 ~ gamma^5: Ad trivial on even; on odd -1; count (indices + Clifford rank +
  derivatives) = dimension mod 2 for all recorded Dirac data -> I-count works.
- 10d remark: single reflection flips 10d chirality; paired with a transverse reflection it is a symmetry.

## KEY FINDING (2026-12-14, mid-run)
- The radial block background is NOT invariant under the recorded P (chart and matrix index x2 -> -x2) for the
  Dirac KERNEL: P maps Theta^12 -> -Theta^12; bosonic Gaussian fields and O_f are even in Theta^12 (invariant),
  the kernel rho gamma^mu Theta^{mu nu} d_nu is linear (sym217 E: kernel not invariant, O_f invariant, both lifts).
  => with P the Dirac doubled data differ from the background at ZEROTH order (bounded no-go for P).
- Positive route: P* = (chart x2 -> -x2, matrix index X_1 -> -X_1) = P composed with the matrix-index-only
  rotation by pi of the (1,2) plane. Unique matrix-index map (L_m = Theta P Theta^-1 = P1). Preserves Dirac kernel,
  O_f, and bosonic fields. Lifts gamma^1 (sigma=-1), gamma5 gamma^1 (sigma=+1). Lemma/I-count extend with P*.
- 10d: X_1 -> -X_1 flips Gamma11 chirality; pair with a transverse reflection X_5 -> -X_5 (lift (gamma^1 gamma5) x rho^1).
- sym217 section E rewritten with (Lc, Lm) pairs; I-check uses polynomial b (Function-derivative xreplace fails).
- Resumed after usage reset; PRE re-hashed a3865d56... OK.

## progress (2026-12-14 ~16:45)
- lattice217.py: LATTICE217 PASS 48/48 seeds 217 and 90731 (kernel-level, Clifford-odd; L0-L5, T1/T1b, T2 eta=i,
  T3 recorded P, T4 R_pi-breaking). Note T1b: Clifford-even direction has zero first-order datum on odd background.
- payload_src_r1.tex written (Write), edited by edit217_r1.py (bytes([92])). SRC 0564cee3.../6798 B;
  INS 0f1b05ed.../6814 B/15 CRLF; POST caadd596a9057e74d1f67f61e896b94e393c27ee/1,324,728 B; payload POST L2928-2942;
  closer 14 -> 15. make217_r1 CLEAN; test_pins_r1 ALL PINS VERIFIED.
- sym217.py full run in background (slow, > 9 min with 600 s cap) -> may need splitting into parts.
- cert217_r1.py running in background.

## final (2026-12-14)
- sym217 SYM217 PASS 61/61 (~50 s after switching to cancel; E I-check uses rational b). lattice217 48/48 x2 seeds.
- cert217_r1 CERT217-R1 PASS (569 pp, 0 undefined, 0 overfull > 2pt; NEG probes restricted to strings absent from book).
- proposal-r1.md written. Pins: PRE a3865d56 / SRC 0564cee3 / INS 0f1b05ed (6814 B, 15 CRLF) / POST caadd596 (1,324,728 B).
- appH re-hashed at end: still PRE. Ready for gatekeeper.

## round 2 (2026-12-14)
- review-r1: ACCEPT WITH REQUIRED REVISIONS (M1 major; m1, m2, m3 minor). PRE re-hashed a3865d56... (unchanged).
- edit217_r2.py (bytes([92]) placeholders): M1 snippet verbatim (392 B, byte-checked against review), M1-consistency
  ("With rho_D defined with P_*, the first of the two hypotheses"), m1 (replicas), m2 (four-dimensional Clifford
  algebra). Backslashes 328 -> 347 (ast +2, rho +2, Sigma +1); 0 control bytes. m3 NOT bundled (queued follow-up).
- make217_r2 CLEAN (replaced-wording guard 7 tokens + CTRLs, M1-condition CTRL); test_pins_r2 ALL PINS VERIFIED;
  cert217_r2 PASS (569 pp, 0 undefined, 0 overfull > 2pt, 14 new probes unique vs whole book source).
- Pins: SRC a07099dd.../7255 B; INS b75ea024.../7271 B/15 CRLF; POST 30fc1acf7da877a93f1a4fdc0c39f9015a86a272/1,325,185 B;
  payload POST L2928-2942; closer 14 -> 15. sym217/lattice217 not re-run (nothing they check changed).
- proposal-r2.md written. appH re-hashed at end: still PRE.
