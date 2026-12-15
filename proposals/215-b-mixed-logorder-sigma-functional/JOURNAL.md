# Item 215 journal (B.nonblock-h2-mixed-logorder-sigma-functional, round 1)

## 2026-12-13 start
- PRE live appH sha1 36c529d76d2961804a2dba2e95457b0da177fa66, 1,299,457 B (verified). DIGEST CURRENT (dirty tree).
- Read: digest; appH Problem B ledger + Missing step (L2199-2235); L2396-2440 (cone log coefficient at (6,2),
  contact terms, content dependence with sigma_per/cmp/fs, bundle-curvature entropy); L2690-2760 (rotation-covariant
  directions, DtN, Gauss-law edge, edge integral); L2761-2856 (items 165, 207, 211 paragraphs, Nearest anchor);
  Presentation A L4939-5104 (operators, B_sigma, sqrt G tr(R/6 - E)); review 211-r2; ledger ## 211; SME scout
  20261213-1751 Route 3 (leads only, not used as sources).
- jet211.py copied byte-identically (sha1 bebefc55...) into this folder.

## analytic results (hand derivation, then exact arithmetic)
- delta G at first order with delta rho = 0: diagonal part 2 phi (G_perp - G_par), phi = dw34/b (traceless);
  mixed part h_{i gamma}; h on Sigma conformally flat.
- D[R] = -16 F'F^-3 da - 2 Jt/F^2 (Delta_perp and Delta_par terms cancel by delta rho = 0 and closedness).
- D[R_ijij] = -16 F'F^-3 da - 2 b Delta_perp dw34 / F^2 (normal block rescaled by 1 + 2 phi).
- D[R_Sigma] = -Delta_par(da/b^2) (Euler density topological); D[R_ii] from Gauss equation at first order.
- tau_Omega: D[tau] = -D[R_ijij] (exact arithmetic; independent of the unit J chosen).
- Integrated: A = F'F^-3 Int da, Y = F^-2 Int b Delta_perp dw34, Z = Int R_Sigma da.
  per: 4N/5 A - 3N/10 Y + (6-N_s)/8 Z; cmp: (16kX - 6N/5) A + (2kX - N/20) Y - (6-N_s)/16 Z;
  fs: 4N/5 A - (3N/10 + 2 n_D) Y + (6-N_s)/8 Z. (6,2): per = cmp = 0, fs = -4Y (pointwise 2(Jt - b lpw)/F^2).

## verification
- coeff215.py COEFF215 PASS.
- verify215.py VERIFY215 PASS 26/0, controls 17/0 (19 s) [before adding the recorded-relation check].
- verify215_span.py: dim V = 56; first run too slow (sympy Matrix.rank); switched to DomainMatrix rank.
- verify215_span.py: 8 backgrounds (default 0-3, alt 0-3) all VERIFY215-SPAN PASS, 617/0 checks each, rank 56 = dim V.
- verify215.py (with recorded tau relation check) PASS 27/0, controls 17/0; seed 90731 PASS 27/0.

## payload + generator
- payload_src_r1.tex written with the Write tool (literal bytes); wording fixes only via edit215_r1.py
  (bytes([92]) for backslashes): Kabat sign (-16A), "both fail", long inline (93 B) split, tau sentence scoped
  to exact arithmetic at the stated backgrounds.
- make215_r1.py PASS: SRC ea7143e4.../9,108 B; INS 8e513623.../9,155 B/46 CRLF; POST 7052f87f.../1,308,612 B;
  anchor PRE L2856; payload POST L2856-2901; B closer 12 -> 13; 23 kit CTRL-FIRED + generator CTRLs.
- test_pins_r1.py ALL PINS VERIFIED.
- cert215_r1.py CERT215-R1 PASS: 563 pages, overfull 0 (max 0.000pt), 0 undefined/multiply, diff --check clean,
  probes 1 each, PDF closer 13 = source 13.

## proposal
- proposal-r1.md built by build_proposal215_r1.py from proposal-r1.template.md (latex block == payload bytes).
- DONE for round 1 (awaiting gatekeeper). chapters/ untouched (appH sha1 36c529d7... = PRE).

## 2026-12-14 round 2 (review-r1: ACCEPT WITH REQUIRED REVISIONS, OPEN 0/2)
- PRE re-hashed: 36c529d76d2961804a2dba2e95457b0da177fa66, 1,299,457 B (= live appH).
- F1: fully symbolic run (8 bg + 56 direction symbols) timed out at 590 s in the Riemann stage (scratchpad, not kept).
  Switched to basis + linearity: sym215_r2.py, 56 basis directions with the 8 background symbols (F0, b0 > 0;
  others real), gauge-fixed cubic varpi (71 = 140 - 69; 15 solved by delta rho = 0; 56 free), Pool(12).
  SYM215-R2 PASS 24/0, 7 controls (wall ~30 s); SYM_SEED=777 x6 workers PASS (~63 s). (T) and (Tfix) hold
  identically; (R) (Rn) (Ri) (RS) also general-jet. tau relation is now an established identity (computer algebra).
- F2: indep215_r2.py INDEP215-R2 PASS 17/0, 5 controls: chi = d_3 v (line integral 0) gives d_3 = 0, d_4 = 2v
  (compact); Y = -2F^-2 Int v d_3 b = -8192/30625 != 0; constant b gives Y = Z = 0; swap for b = b(x4).
- Payload edits via edit215_r2.py ('@' -> bytes([92]); '#NL#' -> newline; note: an earlier '@n' placeholder
  would have hit neq/nabla/nu, replaced before any run). Heredoc double-backslash collapse observed in tool
  input; all later scripts avoid backslashes (chr(92)/bytes([92])).
- payload_src_r2.tex a8abbbde.../9,920 B; INS 6538a54e.../9,971 B/50 CRLF; POST 6568bdcf.../1,309,428 B;
  anchor PRE L2856 / POST L2906; closer 12 -> 13.
- make215_r2.py PASS (r1->r2 command deltas, 6 replaced-wording guards, 32 pins); test_pins_r2.py ALL PINS
  VERIFIED; cert215_r2.py CERT215-R2 PASS (563 pp, overfull 0, undefined 0, new probes 0 in live appH / 1 in PDF).
- verify215.py re-run (default, seed 4471) PASS 27/0; coeff215.py PASS.
- proposal-r2.md built by build_proposal215_r2.py (latex block == payload_src_r2.tex). chapters/ untouched.
