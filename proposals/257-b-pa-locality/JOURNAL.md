# JOURNAL 257-b-pa-locality (round 1)

- 2026-12-21 start. PRE appH sha1 9cc220aa4c961c1c066ee8fdd0978850ecbeb43c confirmed. DIGEST CURRENT (dirty tree).
- Read: appH L2196-2810 (B entry, items 252-256), L3190-3300 (first law, replica insertion, cone coefficient, contact, normalisation),
  L3588-3700 (Renyi constant-Theta, modular flow block class, rotation-covariant dirs, DtN area formula), L3736-3780 (LUV^2 locality on cover, Gauss edge).
- Key finding so far: L3739-3743 already records LUV^2 flat-cone value for every regular pulled-back background (wedge Sigma).
  Gap for P_A = bounded region / closed Sigma without rotation or reflection symmetry; doubled (kinked) data; cutoff dependence on rho; edge; cut sector; EE equality.
- Plan: frozen-tangent-cone (dimension-counting) lemma for closed Sigma; sympy check of rho-conjugation E and flat connection; FEM cone numerics with teeth.
- verify_identities.py: ALL PASS (C1 rho-weighted = Laplace type, omega=dsigma/2 flat, conjugation removes drift, 2D general + 4D diag;
  C2 sqrt G = rho^2, G-volume per state (2pi)^2 rho; C3 cutoff magnitudes: eta-mag varies on delta rho=0 by 2 th1 F12 (th1^2-th2^2); rescaling 2(th1^2-th2^2), G-mag -2(th1^-2-th2^-2)).
- fem_cone.py first run (NR=44,NTH=48): differences V1-F1 ~ 0.25 s (O(s)), V2 ~ O(s) tiny, T1 kink ~0.065 sqrt(s) (order-Lambda term), T2 singular rho far from -1/8.
  Absolute F0 calibration off by lattice error ~h/sqrt(s) (-0.1535 at s=.004). Running convergence study (background).
- Overlap check: B.edge-sector-state (rank 31, blocked, D-part, kappa_X remainder = coefficient VALUE) - disjoint from locality; B.relational-wedge (rank 12) = the cut-sector part of P_A; not attempted here; recorded as remaining.
- Decision: headline = locality lemma for closed Sigma=dD on fixed-state (doubled) replica; plus cutoff condition (bounded fork); no new citation planned (Solodukhin2011 in bib).
- fem_convergence: F0/F1 extrapolate to -0.125 (within 0.001), T2 to -0.0108 Bessel (within 0.003). fem_sweep n=3, kink linearity, 2nd family: ALL PASS.
- Solodukhin2011 body verified by me (pdftotext): eq (48)-(49) leading s_{d-2} prop. to area for smooth closed Sigma; other terms local, even in k; sec 3.5 rotational symmetry caveat -> extra terms subleading.
- payload_src_r1.tex -> gen_payload_257.py: guards CLEAN, all controls FIRED; INS e88a8306... 8980 B 99 CRLF; POST 9ca612aa... 1450687 B. CERT PASS (0 undef, 0 overfull).
- Next: proposal-r1.md.
- proposal-r1.md written; latex block verified verbatim vs payload_src_r1.tex. DONE r1.
- 2026-12-21 round 2: review-r1 ACCEPT WITH REQUIRED REVISIONS. Applied snippets (a)-(d) verbatim + F3 + F5 via make_src_r2.py (6 hunks). verify_double_r2.py ALL PASS (F1 geometry).
  gen_payload_257_r2.py: guards CLEAN, all CTRL/XCTRL FIRED; INS 4a8784a4... 9686 B CRLF 106; POST b06c801a... 1451393 B (independent slice equal). quote-check r2 14 OK ALL PASS. CERT PASS (0 undef, 0 overfull). S2 -> FU-1 (not folded). proposal-r2.md written. DONE r2.
