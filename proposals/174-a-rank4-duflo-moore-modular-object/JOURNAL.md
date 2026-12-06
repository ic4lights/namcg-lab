# Item 174 journal

2026-12-06
- Re-hashed PRE: appH sha1 c5f79e808752add37ca0835057272d95c3ca357d, 1,080,031 B (matches the dispatch pin).
  make_digest --check: DIGEST CURRENT (vacuous on a dirty tree; PRE hash is the real pin).
- Read: appH L1-218 (ledger label, Free/Poisson lemma, General sector, explicit Weyl data, order-Theta^2 paragraphs,
  rank-4 stationary point, Weyl pairs, trace/closedness, local form, per-order vanishing), L418-442 (state and
  modular compatibility), L1032-1103 (item 173, Missing step); ch17 L375-393, L671-676; scout Route 2 + caveats;
  frontier edge and lead; ledger grep for modular/U_ent/Tomita/Duflo (no Duflo-Moore route tried before; the only
  earlier modular route on this background is the abelian single-extension triviality at appH L418-442).
- Derived group law from the representation: pi(b,a) = T_b D_a, (b,a)(b',a') = (b + conj(a) b', a a'); left Haar
  d^2b d^2a/|a|^4; Delta(b,a) = |a|^{-2}. Orthogonality relation by Plancherel in b and u = a zeta: C = 2 pi/|zeta|.
- Plancherel: kernel of pi(F) is F~(zeta, u/zeta)|zeta||u|^{-3}; ||pi(F) M_w||_HS = ||F|| iff w = |u|/(2 pi).
- Modular group of phi_P: Ad |zeta|^{2it} = Ad U_{2t,0}. sigma_t(X_0) = X_0 + 2 ell t. KMS first-order check with
  int {f,g} = -2 ell int g d_0 f: consistent sign.
- Fork: no-go hypotheses listed (proposal). Explored relaxation H1 (algebra/inclusion): dilation-translation
  subgroup {E_0, E_2} gives the ax+b (Borchers) relation exactly; on zeta_1 > 0 the translation generator is positive;
  built the standard subspace from real f supported in (0, inf), proved J Delta^{1/2} psi = psi, standardness,
  equality with the fixed space (core argument), half-sidedness. One-particle only.
- First sign slip caught: with Delta^{1/2} = continuation of e^s psi(e^s zeta) to s = i pi the factor e^{i pi} = -1
  requires psi = i F (not F) for J = complex conjugation. Payload uses i F.
- Scripts: dm174_sym.py (37 PASS lines incl. controls), dm174_num.py (all PASS incl. controls; first run had quadrature
  aliasing in N1 kind 1 and overflow in N3 off-support exponentials - fixed by u-substitution for |a|>1 and by
  restricting the Fourier sum to supp f; tolerances unchanged).
- Notation: renamed group test function F -> \mathfrak f (\Xi is used in sec:status-A), integration variable
  beta -> \varsigma (\beta is a multi-index there), J -> J_{\mathcal L} (\(J\) is a defect conjugation there),
  e^lambda -> "a positive multiple" (lambda and c used there). rename174*_r1.py record these one-shot edits.
- make174.py: all guards CLEAN, all controls FIRED; INS b3463a70..., 8513 B; POST fed15be3..., 1,088,544 B.
- cert174-r1.out: CERT PASS, 507 pp, undefined 0, Overfull > 2pt 0.
- citecheck: DufloMoore1976 VERIFIED doi ok.

2026-12-06 (r2)
- Read review-r1.md (final: ACCEPT WITH REQUIRED REVISIONS), sme-consult-r1.md, review-r1-provisional.md, own r1 files.
  Finding 1 (full scan) is gatekeeper-side; untouched.
- Re-hashed PRE: appH c5f79e80... 1,080,031 B; bib b46df27c... 40,942 B (both match).
- F6: fetched arXiv quant-ph/0302200v3 PDF to session scratchpad (outside repo), pdftotext, read sec. 2 Thm 1,
  the following paragraph ("Duflo and Moore call the square of D_U^-1 the formal degree of the representation U";
  D_U called the Duflo-Moore operator; Haar normalization remark) and Prop. 1 (weight Delta^1/2). Matches payload by
  uniqueness with the vector roles swapped. Option A adopted, cited to Aniello2003 (arXiv-only @misc; journal DOI
  not verified). DM text still unread. Fuehr-Mayer not cited.
- F7: phi -> psi_2, psi -> psi_1 in the orthogonality relation (psi_1, psi_2, P_{pi/2}: 0 hits in sec:status-A).
- F9: read appH L218-270 (cut family); P_{pi/2} = 1(X_2<0), range zeta_1>0. J unique up to phase by irreducibility;
  fixed space of cJ Delta^1/2 is c^1/2 L. dm174_r2_J.py: ALL R2 J CHECKS PASS (controls fired).
- edit174_r2.py (raw-bytes Write-tool script, no heredoc): 11 edits each exactly once, 22 stale-text controls fired;
  backslashes 648 -> 695. payload_src_r2.tex sha1 36949149..., 9,230 B.
- make174_r2.py: all guards CLEAN, all controls FIRED; INS cb1480dc... 9,307 B; POST 4431d929... 1,089,338 B;
  bib POST 1acf6e41... 41,590 B (130 unique keys).
- citecheck bib174_r2.bib: DufloMoore1976 VERIFIED doi ok; Aniello2003 VERIFIED arxiv ok.
- payload_kit selftest PASS. cert174-r2.out: CERT PASS, rc [0,0,0,0], undefined 0, Overfull >2pt 0 (total 0), 507 pp.
- Wrote proposal-r2.md.

2026-12-06 (r3)
- Read review-r2.md in full (ACCEPT WITH REQUIRED REVISIONS; finding 1 = payload L50 only).
- Re-hashed PRE: appH c5f79e80... 1,080,031 B; bib b46df27c... 40,942 B (both match).
- edit174_r3.py: L50 replaced by the gatekeeper's first-option snippet verbatim, exactly once (+23 B); 3 stale-text
  controls FIRED; only L50 changed; backslashes 695 -> 699. payload_src_r3.tex sha1 74fe110c..., 9,253 B.
- gen_make174_r3.py -> make174_r3.py (13 exactly-once replacements of make174_r2.py; adds forbid-stale-L50 and the
  corrected L50 as required token, both with controls; bib POST asserted equal to bib-spliced-r2.bib).
- make174_r3.py: all guards CLEAN, all controls FIRED; INS 634d42dc... 9,330 B (76 CRLF); POST 5ad72b56... 1,089,361 B;
  bib POST 1acf6e41... 41,590 B reused.
- payload_kit selftest PASS. cert174-r3.out: CERT PASS, rc [0,0,0,0], undefined 0, Overfull >2pt 0 (total 0), 507 pp.
- Two heredoc-patch attempts on helper scripts failed their own exactly-once asserts (no output written); helpers
  rewritten with the Write tool. Wrote proposal-r3.md via gen_proposal_r3.py.
