# Item 176 journal (a-rank4-dm-second-quantization)

## 2026-12-06 r1

- PRE re-hash: appH sha1 5ad72b56adba3b04662ad1bac6bd46b6280db95f, 1,089,361 B (match); bib sha1
  1acf6e41562218d5eaf3053f09689bea3a2ccc37, 41,590 B (match). `make_digest.py --check`: DIGEST CURRENT (vacuous on
  the dirty tree; pins re-hashed instead).
- Read: MILESTONE.md; appH L1-60 (ledger label, Free/Poisson lemma), L146-175 (rank-4 point, Weyl pairs),
  L1096-1183 (item 174 paragraph, Missing step); appB L1-40, L100-152; ch06 def:rhoD (L125-165), def:Uent
  (L285-300); ch17 L375-393, L668-678; review-174 r2 (avenues L170-215) and r3; frontier.yaml edges
  A.map.rank4-dm-second-quantization and A.map.rank4-dm-k0-symbol-vs-x0; scout 20261205-1701 (no route on this
  edge; excluded records not used).
- Literature actually read (PDF text): Araki-Zsido arXiv:math/0412061v3 (Thm 2.1, p.7: hsm hypothesis
  Delta_M^{it} N Delta_M^{-it} subset N for t<=0, P=(1/2pi)(log Delta_N - log Delta_M), items (1)-(6));
  Longo arXiv:1901.02366v2 (Sect. 2: Fock space, Weyl unitaries V(h), Prop 2.1 (a)-(c); Prop 3.1 and eq. (5)).
- Decision: Bose (CCR) functor only; K0-vs-x0 edge not bundled (needs H_quad, no shared derivation).
- Plan: (i) hsm inclusion N=R(T(1)L) subset M=R(L) with explicit data; (ii) coherent relative entropies;
  (iii) relative commutant: interval subspace K_(0,1)=V^{-1}L via a Moebius isometry, its modular generator as a
  function of X_0, X_2; (iv) vacuum = Fock, not matrix-derived.
- Scripts: dm176_sym.py (19 checks PASS), dm176_num.py (37 PASS, controls fire; first run too slow, grids reduced;
  control scaling fixed to relative-to-|ref|).
- Coordinator FYI: SME scout 20261206-0838 Route 1 weighed. Neeb-Olafsson / Lechner-Scotford not read -> not cited.
  SME 'solvable => no sl(2,R)' holds only for the X_k span; C=X2^{-1}X0(X0-i ell) completes sl(2,R) on H_- (S6).
- make176.py: heredoc ate backslashes once (backslash-v) -> all fixes via fix176_r1.py (raw strings). K->E renamed (collision).
- Cert run 1: CERT FAIL (2 displays 2.09pt, 3.28pt). Split; cert run 2: CERT PASS, 0 overfull, 509 pages.
- Final: INS b6c180d5122f26148c0fe1fb9d14a698949b5af3 9403 B; POST appH 92a7c2ff80f599770ea61c4c8030fa9f8123569a
  1098764 B; POST bib 4dedf199ac2cd2cc2a27206992862d8af826d25c 42375 B. citecheck both VERIFIED.
- proposal-r1.md written. Scratch cert dir cert176k (kept log) left in the session scratchpad (outside repo;
  rm was not permitted).

## 2026-12-06 r2

- Read review-r1.md in full (ACCEPT WITH REQUIRED REVISIONS; F1 required, F2 recommended, F3 optional, F4 note).
- PRE re-hash: appH 5ad72b56adba3b04662ad1bac6bd46b6280db95f 1,089,361 B (match); bib
  1acf6e41562218d5eaf3053f09689bea3a2ccc37 41,590 B (match).
- edit176_r2.py (raw strings): payload_src_r1.tex (pinned, untouched) -> payload_src_r2.tex; lines 43 (F3), 59 and 67
  (F1, gatekeeper snippets verbatim), 72 (F2) replaced once each; stale-text controls fired; display L68-71 kept.
  "L67-68" read as L67 only (L68 is the display opener). payload_src_r2.tex sha1 f08fa03b...1247, 9770 B.
- make176_r2.py (r1 generator, renamed outputs, SRC pin, bib-POST reuse assertion, REQ2/STALE block with controls):
  INS 5c3527b5a3e920705410c06d82335727278511d7 9854 B CRLF=83; POST 90965513e28a9f7c50292fdbce09c8c4dffe3717
  1099215 B; bib POST = bib-spliced-r1.bib (4dedf199...d25c) byte-identical, reused.
- payload_kit selftest: SELFTEST PASS. Cert (current tree, out of repo, probes 3/3): CERT PASS, 0 undefined,
  0 overfull (max 0.000pt), 509 pages. No split needed.
- fix176_r1.py not re-run; no r1 file modified. proposal-r2.md written.
