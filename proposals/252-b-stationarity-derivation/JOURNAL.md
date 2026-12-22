# Item 252 journal (researcher, round 1)

## Checkpoint 1 (source reading done)
- PRE appH sha1 fc20cb3a9474460171788328fc63ee75102df0d5 / 1,403,744 B (= item-251 POST). DIGEST CURRENT.
- Read: appH L2190-2370 (B entry, missing step, 246/247/251 paragraphs), L2507-2535, L2754-2896,
  L3076-3108 (SD insertion, measure Jacobians), L3110-3230 (replica from algebra, Renyi trace of
  constant-Theta state, modular flow of block class), L3535; ch06 L60-300 (ass:EE, def:rhoD,
  eq:HD-boost, replica, first law, def:allowed); ch17 L640-715; ledger ## 246-251; frontier edge
  B.missing-step-tensor-block-stationarity; scout 20261221-1544.
- Key finding A (normalisation): the Gaussian conical-contact class keeps A_n on the n=1 space, so
  at P=0 it gives ln Z_n = ln Z_1 (not n ln Z_1) and assigns S_D = ln Z_1, dS = -1/2 Tr(G_1 B),
  to an unbranched cover. With the flat-cone normalisation (cover = n copies, B on every sheet,
  W_n = ln Z_n - n ln Z_1 = 0 at P=0) the exact response is Tr(G_1 B G_1 P) only, P the sheet
  partial trace of the contact operator continued to n=1.
- Key finding B (shape fork): normalised class: all-traceless-B stationarity iff P = mu A_1^2;
  all-B iff P=0; no nonzero branch-supported P. Fixed-space class as recorded: a branch-supported
  member of P = 1/2 A_1(1+lambda A_1) exists iff Ran(Pi_c) lies in one eigenspace of A_1.
- Key finding C (non-scalar H): Var_rho(H) = d^2/dn^2 ln Tr rho^n at n=1; scalar iff 0;
  a pure cone term kappa(1/n-n) gives Var = S = 2 kappa. Discharges non-scalar-ness conditionally.
- Scout section-0 reading: partly wrong (the -1/2Tr(G_1B) term is not a volume term killed by
  fixed volume; it is d/de ln Z_1, an artefact of the fixed-space normalisation); its claim
  "ledger shows Y = lambda I coincides with block isotropy" is not in the ledger (isotropic locus
  is item 247's trace coincidence).

## Next: verify252.py, payload, cert, proposal-r1.md

## Checkpoint 2 (artifacts done)
- verify252.py (sha1 1ac2450d...) -> 202 checks, 45 controls, 0 failures; deterministic (output sha1 9f797361...).
- payload_src_r1.tex (sha1 b7c386ae..., LF 5,2xx B) -> INS f6383f67... 5,330 B / 71 CRLF; POST 0391f63d... 1,409,074 B;
  anchor = interface-deformed cone operator paragraph line, PRE L2370; payload POST L2370-2440.
- CERT PASS (593 pp, 0 overfull, 0 undefined, probes 1/1, trailing-space control FIRED).
- Next: proposal-r1.md.

## Checkpoint 3 (proposal written)
- proposal-r1.md written; line refs re-verified (flat-cone L2823, S formula L2828, total insertion L2792,
  c_A=N_tot/6 L3196, N(N+1)/2-1 L2262, hyperplane L3087 unique, area response L3226).
- Milestone suggestion: M3 candidate (normalisation of conical-contact class). No label change.

# Round 2
- review-r1: ACCEPT WITH REQUIRED REVISIONS, M3, PRIOR-CLAIM-ERROR; F1 (major) F2-F4 (minor) F5 (ledger, orchestrator).
- PRE re-hashed live = fc20cb3a... (unchanged). sec:status-B at L2200 spans L2199-3536 (contains L3087) -> E2 uses
  "the paragraph on the normalisation of the conical-contact class above" (D5).
- verify252_r2.py (T9 F2 counterexample) 262/51/0, sha1 out ac42137b...; verify252.py rerun byte-identical.
- gen_payload_252_r2.py: E1 splice + E2 replace_once; INS bfe536d2.../5883 B; POST b8cb58d9.../1,410,013 B; CERT PASS.
- proposal-r2.md written.

# Round 3
- review-r2: ACCEPT WITH REQUIRED REVISIONS (N1 required, N2 bookkeeping). PRE unchanged fc20cb3a.
- N1 replace_once PRE L2255 (+177 B); E1/E2 pinned byte-identical; POST 0dc6d437.../1,410,190 B; CERT PASS 0 overfull.
- D10: pass-2 F2 parenthetical not taken. proposal-r3.md written.
