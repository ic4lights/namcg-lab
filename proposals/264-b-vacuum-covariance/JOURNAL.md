# JOURNAL 264-b-vacuum-covariance (r1)
- [start] PRE appH f06410d59e7a2ee322bcc07f466f1604a77b7076, bib 750790b3...; DIGEST CURRENT (dirty tree; 252-263 accepted uncommitted)
- Read: digest, 263 review-r2 (+r1 relaxations), appH L2806-3125, L3386-3480, L4592-4646, eq:Smatrix (ch03 L140-160), ass:EE (ch06 L71)
- Plan: (A) full-measure cut = tau_D; covariance tau_{RD}[Rc] = U tau_D[c]^T U^-1 = Theta_R tau^dag Theta_R^-1 derived from
  invariance of action (YM; cubic iff C odd-{1,2} comps vanish), gauge fixing, ghosts, measure (orthogonal, Jac 1).
  (B) first order: Herm(tau) = rho_m (reduced state of Psi0+eps*Psi_m), = superposition = mixture = c_even state as OPERATORS;
  anti-Herm part a, Tr(a f(rho0)) = i*Im(...) -> 0 on Euclidean section. (C) R1/R2 are cuts at doubled config (need slice pairing).
  Scripts: lattice 2D cut covariance + teeth (fixed external field, single-side), Herm-part = c_even exponent; finite-dim lemma B; sympy Weyl/C-term.
- [scripts] verify_264_lattice.py ALL PASS (default + 3 off-default; teeth (b) N/A for |D|=1), verify_264_lemma.py ALL PASS
  (default + 2 off-default; F3 fixed to include 2nd-order Psi terms since superposition == rho_m exactly for linear Psi),
  verify_264_matrix.py ALL PASS (M1 fixed: Pbar Theta Pbar^T is neither +-Theta). Outputs saved *.out.
- Next: payload_src_r1.tex, generator gen_payload_264.py (kit), cert, proposal-r1.md
- [gen] payload INS 0bb4d089 6985B 71CRLF; POST 7fee2c36 1510439B; all guards/controls fired; running cert
- [cert] CERT PASS rc=[0,0,0,0], 0 undefined, Overfull 0 (>2pt 0), 621 pages, probe 1, live tree unchanged
- [proposal] proposal-r1.md written (block == payload_src_r1.tex modulo trailing blank line); gen rerun rc=0 with md quote-check 14/14 -> gen_output_r1.txt. DONE r1.
- [r2] review-r1 ACCEPT WRR read; F1-F5 applied in payload_src_r2.tex (snippets verbatim); verify_264_connection.py K0-K5 ALL PASS (+3 off-default); gen_payload_264_r2.py rc0 INS a174e40d 7895B 80CRLF POST 54c307be 1511349B; cert PASS (0 undef, 0 overfull). Writing proposal-r2.md
- [r2 done] proposal-r2.md written (block == payload_src_r2.tex); gen r2 rc0 (40 controls fired, 0 DEAD); r1 artifacts untouched; default outputs of all 4 verify scripts reproduce byte-identically.
