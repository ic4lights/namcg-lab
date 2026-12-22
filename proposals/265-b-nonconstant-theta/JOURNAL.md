# JOURNAL 265-b-nonconstant-theta (round 1)

## Checkpoint 1 (reading)
- PRE appH sha1 54c307bed6c549dda45b5718a149a777c1bd5cb4 confirmed live; bib 750790b3...; DIGEST CURRENT.
- Read: appH L2199-2915 (B entry, missing step, criterion, items 252-257 paragraphs), ledger 252-264 claims, frontier post264 key, ch17 L650-712.
- Plan: relax K4/H3. Cover side Lambda^2 term already local (item 257 frozen tangent cone, "every regular background", under H_loc,H_Lambda).
  Geometric side: first variation of fixed-volume small-ball area about NONCONSTANT background:
  dA|_V = -(2pi/15) l^4 dR_Pi(p) holds about any smooth 3-background (Gray expansion).
  Need: relation of dR_Pi to linearised tree equation about nonconstant Theta-bar (gradient expansion).
  Tool: Hamiltonian frame E_a = Theta^{a mu} d_mu orthonormal for G, [E_a,E_b] = (d_c Theta^{ab}) E_c.

## Checkpoint 2 (key numerical discovery, float)
- jet2.py/onshell2.py fast jets; manuscript scalar identity (Moser para, |W|^2 = -R/2+|V|^2-3/2 box ln rho) reproduced 7e-14 => conventions match.
- OFF-SHELL exact-looking identity (40 random jets, relres 2e-15):
  Ric = -nabla nabla ln rho + 1/4 T1 - 1/2 T2 - 1/2 T4 - T5 + sym(T_{mu nu l} J^l) - sym(w_{mu a} d_a (w_{b nu} J^b))
  T1=T_{mab}T_n^{ab}, T2=T_{abm}T^{ab}_n, T4=sym T_{amb}T^b_n^a, T5=sym T_m^{ab}T_{anb}; T^A_{mn} = -d_A w_{mn}, T^l = Theta^{Al} T^A.
  Linearises to (I2) of item 256. On shell: Einstein(G) = S[rho,T] (quadratic torsion + dilaton) identically.
- Next: exact Fraction verification; variation example (delta rho=0, delta J=0, on-shell bg) delta R_Pi != 0.

## Checkpoint 3
- verify_identity_exact.py: identity exact (0) at 4 random rational OFF-shell jets.
- variation2.py (output variation2_output.txt): constant block s=0 -> dR_Pi=0 (item 256 control); nonconstant on-shell bg,
  delta rho=0 (2nd order), delta J=0 (1st order): dR_Pi != 0; with K(p)=0 bg: dR_Pi == -2 dEin_nn exactly. Obstruction.
- Reflection-symmetric nonconstant on-shell bgs: symmetric class forces block-diagonal omega -> trivial; used K(p)=0 jets instead.
- Next: deterministic proof over Q(theta1): O(4)+scaling reduce to block(theta1,1); Delta = L(j2)+Q(j1); polarization on spanning set.

## Checkpoint 4
- PROOF over Q(theta1): prove_identity_field.py L (80) + Q (820 in 4 chunks) all zero; teeth fire. Outputs proof_out_*.txt.
- exact_example s=0 control: dR_Pi = dEin_nn = 0 exact (item 256 recovered). s=1/10 exact run slow (rational blowup).
- Literature: Steinacker arXiv:2002.02742 (JHEP04(2020)111) Sec 5.5 eqs (5.69)-(5.73) BODY-READ (pdf pp.25-26):
  analogous on-shell Ricci = torsion^2 + rho terms, Einstein eqs with torsion EMT, IKKT cosmological background, mass term, hs-valued.
  citecheck VERIFIED on a copy (bib_payload_r1.bib).
- Notation for payload: \mathfrak T (torsion quadratic), \mathfrak S (stress) unused in chapters.
- Correction: Ein = -nn ln rho + 1/2 G box ln rho + T - 1/2 G trT  (on shell).

## Checkpoint 5
- payload_src_r1.tex written; make_payload_r1.py: guards CLEAN, all CTRL fired, html-entity + backslash survival + quote-check controls.
  PRE 54c307be.../1511349 -> POST 1cb9f5ff.../1519757 ; INS 22368e7e.../8408 B/92 CRLF ; BIB POST f41cd0c0.../44866.
- check_ball_constants.py OK (2pi/15 via 3-sphere Gray check; 4pi/15 ball integral).
- check_einstein_onshell.py OK (Ein=S on shell, 4e-11; teeth fire; S != 0 on shell).
- cert running -> cert_r1_out.txt ; exact example n14 running; variation3 running.

## Checkpoint 6
- exact nonvanishing example timed out twice (rational blow-up); dropped; payload says directions computed in floating point.
- payload regenerated: INS ca175314.../8435 B/92 CRLF; POST 6d018c9b.../1519784 (independent recompute matches); CERT PASS (0 undef, 0 overfull, 623 pp).
- verify_identity_exact 10 seeds: all 0. Proof outputs consolidated prove_identity_field_out.txt.
- jetlib.py / onshell_jets.py are superseded slow prototypes (rm denied by guard; leave, unused).
- Next: proposal-r1.md.

## Checkpoint 7
- payload edited (40 + 780 wording); INS ee503efa.../8442 B/92 CRLF; POST e76438b8.../1519791; recert running (cert265c).
- proposal-r1.md: guard blocked heredoc mentioning bib/ path; write with Write tool instead.

## Checkpoint 8 (final)
- proposal-r1.md written; payload block verified verbatim vs payload_src_r1.tex.
- variation3 SUMMARY: 54 nonconstant, min|dRpi| 0.148, Gauss rel 1.2e-14; 18 controls <= 3.5e-14. CERT PASS (cert265c).
- DONE round 1.

## Round 2
- review-r1 ACCEPT WITH REQUIRED REVISIONS; F1(b) F2 F3 F4 F5 snippets applied verbatim; O1 declined (4 reasons); O2 fixed.
- payload_src_r2.tex (LF); make_payload_r2.py: INS 480e3cbf.../9219 B/102 CRLF; POST 6f43d091.../1520568; BIB POST f41cd0c0.../44866 unchanged.
- recompute_r2_out.txt matches; cert_r2_out.txt CERT PASS (0 undef, 0 overfull, 623 pp); citecheck VERIFIED.
- proposal-r2.md written via embed_r2.py from proposal-r2.template.md (latex block == payload). DONE round 2.
