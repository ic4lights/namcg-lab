# 311 notes (fundamentality, round 1)

- Digest: `make_digest --check` = DIGEST CURRENT (dirty-chapters: yes; check is vacuous on dirty tree, so all cited passages were read directly).
- Read in full: ch03 L90-418; appH L3089-3323 (items 216-222 constant-block paragraphs + Missing step A); appH L6050-6159 (B fermionic content, gluing, (6,2) passages); appH L7885-7893 (D one loop about commuting matrices); appH L9272-9290 (F supertrace at arbitrary fluctuation); ch17 L705-775 (sec:ch17-done); ch02 L495-505; ch09 L185-198; ch16 L172-186; 309 review-r2 relaxations; ledger ## 221/222 (A).
- Register scan: `register_scan.py` -> `register_scan.out` (473 hit lines; keyword list in script). Sentence-level reads of appH 4721, 6065-6074, 6133, 6147, 6708, 7844, 7883, 7888-7892, 7935, 7942, 8035, 8193-8195, 8219, 9066, 9077, 9272-9283, 9366-9367, 9570.
- Key register facts:
  * ch03 L155/182-186: S_matter(Psi,X) symbolic, Psi "functions of the matrices" (statistics not stated).
  * ch03 L195: def:matrix-coords-ext says eta contracts indices "in the matter term" -> implicit: matter term carries a matrix-index contraction.
  * ch02 L501-505: "NAMCG ... is bosonic at the microscopic level. Fermionic matter can be coupled to the emergent vierbein later".
  * appH 7888, 8035, 8219, 9272, 9367: "Equation (Smatrix) is bosonic"; IKKT fermions "supplied as an input".
  * appH 7935, 7942: "S_matter ... a symbolic placeholder that has never been specified"; closing C/D slice selection "would require an explicit S_matter".
  * appH 6065-6074, 6147: n_D=2, N_s=6 = IKKT content used as parameter in B; "They do not derive the content, the fermion coupling ... which belong to Problem A"; "contents != (6,2) are parameters ..., not proposed field contents".
  * appH 8193-8195 (E): premise (P2) "supplied fermion is a single Majorana-Weyl spinor" + (P1) fixes t in {1,9}.
  * appH 7892 (D): with IKKT content + common shift, Gamma[X0+A]-Gamma[X0]=O(A^4) about commuting matrices (exact corollary of species sums).
  * appH 9276-9283 (F): species sums n<=3 vanish for every X (Poisson limit), Duhamel argument needs no commutation.
  * ch17 sec:ch17-done D1: "field content stated"; F: "computed from the specified operators".
- Derivation idea for H1 under O2: background with central commutators (constant block) -> each Z_i is first order in fluctuation -> species sums kill orders 0..3 -> one-loop self-energy (second variation) vanishes identically, planar and nonplanar, common regulator. Same argument as appH 7892, central instead of zero commutators.
- On the finite-N clock-shift torus, Hermitian background commutators are not central -> residual O(Zbar^2); feasibility probe `probe_311.py`.
- Probe results (probe_311.out): C1 Hessian/operator PASS; C2 Clifford PASS; C3 commuting bg: bos d2=+10.40, full d2=5e-8 (reproduces appH 7892).
  C4 torus: H_V+s has negative modes for s=0.01 at all N and for s=1 at N<=5 -> those rows not meaningful. Rows with H_V+s>0 (s=1, N=7,9): |full/bos| = 1.8e-2, 1.7e-2, 1.5e-1 (N=7, p=(1,0),(1,1),(3,0)); 4.4e-3, 3.0e-3, 2.1e-2 (N=9). Probe only.
- probe_311_content.out: count-balanced D=3,4,6 (Dirac 2,4,8, weight -1/4 lndet) nonzero; D=10 Weyl16 -> 3.6e-8; D=10 Dirac32 -> full = -bos exactly (linearity control).
- check_torus_eom.out: torus eom residual = 4 sin^2(pi/N) X_a (not stationary), commutators non-central (~sin(2pi/N)).
- Derived: at central-commutator background, delta^2 Gamma = 1/2 c0 T1 - 1/2 (sum w tr Sigma Sigma) T2; count c0 = D-2-s/2, index -2+s/8 (vector tr(S12 S12)=-2, spinor -s/4, weight -1/2 per comp) -> both zero iff D=10, s=16.
- Literature (fetched abstracts): MSTo hep-th/0002075 (poles in Theta absent in SUSY; 16 supercharges anomalous effects seem absent); Blaschke-Steinacker 1109.3097 JHEP1110:120 (IKKT 1-loop on NC brane UV finite, UV/IR benign; SUSY breaking via compact extra dims induces gravity); Hanada-Shimada 1410.4503 (commutative limit continuous for 4d N=4 NC SYM, all orders); MVRS hep-th/9912072 (UV/IR mixing; abstract silent on SUSY); Blaschke-Steinacker-Wohlgenannt 1012.4344 (heat kernel for matrix Dirac operator; abstract only). Steinacker review 1003.4134 claim "almost unique model without UV/IR mixing at one loop" seen only in a search snippet -> not independently verified.
- proposal-r1.md written (recommendation O2 no-reality + O4; O2-MW excluded; integration stops for author).
