# Item 179 journal (A.map.rank4-dm-k0-symbol-vs-x0, structural half)

- 2026-12-06 start. PRE re-hashed: appH sha1 90965513e28a9f7c50292fdbce09c8c4dffe3717, 1099215 B (match);
  bib sha1 4dedf199ac2cd2cc2a27206992862d8af826d25c (match). make_digest --check: DIGEST CURRENT (vacuous on dirty tree; pins re-hashed instead).
- Read: appH L12-60 (ledger, Free/Poisson lemma), L140-175 (rank-4 point, Weyl pairs), L1096-1263 (items 174, 176, Missing step),
  ch17 L375-393, L671-676, appB L116-150 (BW normalization H_W = 2pi x boost charge), ch06 def:rhoD (H_D = -ln rho_D),
  review-176-r1 avenues + sl(2,R) adjudication, review-174-r2 avenues, frontier edge, scout Route 2.
- Read Morinelli-Neeb arXiv:2312.12182v1 pp.1-8, 14-16, 23-30 myself (PDF). FINDING: scout transcribed hypothesis (b)
  as a UNION; the paper (p.4 and Thm 3.1 p.23) has the INTERSECTION V_N = cap_{g in N} U(g)V cyclic. Remark 3.2:
  equivalent to a cyclic K with U(g)K in V for g in N. p.27-28: without (b), standard subspaces with
  Delta = e^{2 pi i dU(h)} exist for any h with i dU(h) ~ -i dU(h) via a conjugation (so (b) is load-bearing).
  Thm 3.7 (p.29): operator-algebra version with (Uni),(M),(Fix),(Reg),(Mod).
- citecheck MorinelliNeeb2023Euler: VERIFIED (arXiv). No journal version found (not independently verified).
- Normalization discrepancy flagged: orchestrator wrote K0 = dGamma(2pi X0/l); with eq:appB-BW (H = 2pi x boost charge) and
  the L26 reading (symbol of K0 = boost charge) the requirement reads 2pi K0 = -ln Delta. Decision: state both explicitly.
- Lie-algebra classification proved by hand + euler179_sym.py (40 PASS): Euler set = +-E0 + [g,g], two Aut-inequivalent
  orbits, tau_{E0} = Ad e^{pi E1} inner, pi of real type.
- (b) proved in Remark-3.2 form with L_c (cone vsig > 1+|ups|) and O = {|b| < min(1,|a|)} (inversion-invariant;
  {|b|<|a|} is not, C8). Cone needed (C2/C6). Fock (Reg) for M_0 and M_0' via M(L_c), M(J L_c).
- Caveat found while drafting: pi|G_- is reducible on H_- (functions of upsilon commute) -> B fixed only up to a
  unimodular function of upsilon there. Dropped a draft "no constant term" claim (U_{alpha,0} shifts X0 by constants).
- Payload: emit179_r1.py (raw string) + two one-off fixers (inline-length split; Remark 3.2 cite). make179.py: 57 CTRL-FIRED,
  INS 8eb82450fc8570a8dc3d1dc51ecd1791093cc982 10961 B; POST 42086d3ffa357c41eebcb509881828dd1b486d52 1110176 B;
  bib POST 998b517f4569af2a6923c067ed5ec48f603ab4f3 42597 B. cert179-r1.out: CERT PASS, 0 undefined, 0 overfull, 513 pp.
- proposal-r1.md written; latex block verified byte-equal to payload_src_r1.tex. Repo files outside this folder untouched
  (appH/bib sha1 re-checked after all runs).
- 2026-12-06 r2 (review-r1: ACCEPT WITH REQUIRED REVISIONS, m1-m3 minor wording). PRE re-hashed: appH 90965513e28a9f7c50292fdbce09c8c4dffe3717
  1099215 B, bib 4dedf199ac2cd2cc2a27206992862d8af826d25c (match). edit179_r2.py (raw strings, from pinned payload_src_r1.tex): R3 and
  R1/R2 gatekeeper snippets verbatim; m4 adopted (explicit (Reg): Psi_F cyclic for cap_{g in O_M} Gamma_F(pi(g)) M Gamma_F(pi(g))^*, display;
  neighbourhood named O_M since \(N\) is the matrix size 13x in sec:status-A); Fock-cyclicity cite and gamma_k unchanged. Each edit once,
  stale-text control fired. payload_src_r2.tex sha1 b0ba34352d99f2cf7b0e06c1c757be915cbcf415 11363 B (821 -> 859 backslashes).
  make179_r2.py: 69 CTRL-FIRED, 39 required tokens, stale-r1 guard, notation 15 symbols CLEAN, kappa scoped to eq:appB-BW;
  INS 271a7b3fcf4e05f63c77197541aa153915be6cc7 11432 B; POST 933c6dcb66bcb2906917f98bc5a52d4cb315f2b0 1110647 B;
  bib POST = bib-spliced-r1.bib 998b517f4569af2a6923c067ed5ec48f603ab4f3 (reused, not rewritten). payload_kit selftest PASS.
  cert179-r2.out (current tree + appH POST + bib POST): CERT PASS, 0 undefined, 0 overfull, 513 pp. proposal-r2.md written (latex
  block byte-equal to payload_src_r2.tex). No r1 file edited, no fix_*.py re-run; appH/bib sha1 re-checked unchanged.
