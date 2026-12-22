# JOURNAL - item 263 (b-reading-selection), round 1

## Checkpoint 1 (sources read)
- PRE pins: appH sha1 a373d096cac373a8f8bcaadccb796261187f07da; bib 4f0008831b07f7c1277f0dd8a5c8a44b17698ada. DIGEST CURRENT (dirty tree).
- Read in full: appH L2196-3390 (Problem B entry, missing step, items 252-262), L4224-4245 (reflection of the slice),
  L4246-4264 (DtN, P_ast), L4519-4552 (Dirac + reflection; conjugate of half-space state incl. "No reflection of the
  slice from the matrix algebra", OS input), ch06 L40-175 (ass:EE, def:rhoD, ch6-modular), ch17 L645-715,
  ledger ## 259-262, review-259 r1/r2 h1 mentions, scout 20261222-0443 R4, frontier target entry.
- Plan (positive): (L1) Hilbert-space first-order lemma: first-order pseudo-Renyi/pseudo-entropy of the transition
  matrix = mean of the two single-state first-order values + i*(Im parts); real for real preparing data.
  (L2) covariance selection: R_pi (rotation by pi in the (1,2) plane, SO(4), automorphism of the Weyl algebra,
  symmetry of the constant block) exchanges H_- and H_+; any covariant assignment with first-order data in the affine
  class of the readings has the R3 value; single-side readings are not covariant (item-259 odd term nonzero).
  (L3) R3 first-order value = first-order Renyi data of genuine states: superposition, mixture, state of the
  reflection-even part c_+ (scalar sectors outright; whole content under the recorded OS input).
  Teeth: complex data -> imaginary part; second order: tau_D can have negative eigenvalues (2-oscillator b<0).

## Checkpoint 2 (scripts done, resumed after rate limit)
- verify_263_lemma.py -> ALL PASS (L1 real/complex, superposition/mixture, teeth: Im part, 2nd order e^2).
- verify_263_lattice.py -> ALL PASS default and off-default (--L 9 --T 4 --m2 0.05 --seed 7): G0-G6.
- Found prior integrated text: appH L4499-4503 (radial block, wedge) already records that the first-order replica
  data of the integral over the background are the mean of the two states (via R_pi about Sigma); L3108-3111 records
  the same for small balls at the constant block. New content of 263 = Hilbert-space lemma with Im part and
  genuine states, covariance selection, beyond-first-order non-positivity. Must cite both, not re-claim.
- Citation: Mollabashi et al. PRL 126 081601 (arXiv:2011.09648), body read (eq. (1),(2) definition; eq. (12)
  first-law-like relation; "both signs possible even in a two qubit example").
- Next: payload_src_r1.tex, bib insert, generator with kit + controls, cert, proposal-r1.md.
- payload, gen, cert done (CERT PASS, POST c556e8a0...). Next: proposal-r1.md
- proposal-r1.md assembled (latex block verified == payload_src_r1.tex). DONE r1.

# Round 2
- review-r1: ACCEPT WITH REQUIRED REVISIONS (F1 major, F2-F4 minor, F5 record). PRE pins re-hashed unchanged.
- make_src_r2.py applies the four review snippets verbatim -> payload_src_r2.tex (66094c1d...).
- gen_payload_263_r2.py: quote-check vs review-r1.md fences (4/4, QCTRL fired), withdrawn-r1 guards, all controls FIRED.
- INS 797b9588... 8874 B CRLF 95; appH POST f06410d5... 1503454 B; bib POST 750790b3... unchanged; CERT PASS.
- Next: proposal-r2.md.
- proposal-r2.md written; md latex block verified == payload_src_r2.tex. DONE r2.
