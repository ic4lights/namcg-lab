#!/usr/bin/env python3
"""Builds proposal-r2.md from proposal-r1.md (targeted, exactly-once text edits; latex block replaced by the r2
payload source; generator/cert output pasted verbatim).  Run from this folder after make_payload_r2.py and the cert."""
p = open('proposal-r1.md', encoding='utf-8').read()
src = open('payload_src_appH_r2.tex', encoding='ascii').read()


def rep(old, new):
    global p
    assert p.count(old) == 1, (old[:60], p.count(old))
    p = p.replace(old, new, 1)


rep('# Proposal 298-a-pomega-slice-momenta-state, round 1\n\nProposed ordinal 212. The gatekeeper review of this item carries the mandatory 3(a) full scan.\n',
    '''# Proposal 298-a-pomega-slice-momenta-state, round 2

Proposed ordinal 212. The gatekeeper review of this item carries the mandatory 3(a) full scan.
Round 2 addresses the gatekeeper math pass `scratch/gk298/review-math-r1.md` (PROVISIONAL-VERDICT AWRR; blocking 0,
major 2, minor 4). No mathematical content changed; the verification scripts and their outputs are unchanged.

## Response to review-math-r1 (F1-F6)

All F1-F5 replacements were applied verbatim (each exactly once, asserted in `make_payload_r2.py`, listed in
`diff_r1_r2.txt`). I found no error in any of them; each is a correct narrowing.

| Finding | Severity | Change | Why it is right |
|---|---|---|---|
| F1 | major | (ii): hypothesis "real, antisymmetric, bounded **and acting at fixed x^2**, with [Xi,1_R(J)] = T_w" | [Xi,1_R(J)] = T_w fixes Xi only up to an Xi' commuting with 1_R(J); such block-diagonal Xi' need not commute with J_2, so "Then Xi commutes with J_2" did not follow. The construction only uses Xi_h with b_2 = 0, which is fibred over x^2 (Research (ii) setup), so the added hypothesis costs nothing and the next sentence now follows. |
| F2 | major | (iii): "are **taken to be** the cover integrals ..., **which** equal those along dR with the data pulled back" | B's path-integral reading (appH L3497-3502) is for regions of the reflection plane Pi. A region on a Euclidean-displaced surface has no reflection-positive state on that surface, so the cover integral is a prescription (as 210 (i) already words it). The second equality (pull-back to the fixed cover) is exact and stays asserted. |
| F3 | minor | (iii): "and V = 2 h-bar b; for q_2 != 0 the weight of this Xi_h equals kappa only on the pairs whose midpoint lies on Pi." | With h-bar frozen on Pi the pair (y, y+b) has weight from h-bar at (y+b/2)_J, carrying cos(q_J.(y+b/2)_J) = cos(q.y + q.b/2 - q_2(y_2+b_2/2)) = cos(q.y - q_2(y_2+b_2/2)) (q.b = 0). This equals cos(q.y) on all pairs iff q_2 = 0, and otherwise only where y_2 + b_2/2 = 0, i.e. midpoint on Pi. So for q_2 != 0 the flow part is that of the slice data, not of P-dot_omega off Pi; the added clause states this. |
| F4 | minor | closer: "... with the change of the L_UV^2 term along the flow taken from Section~\\ref{sec:status-B} under its hypotheses, and symbolic checks ..." | The L_UV^2 statement in (iii) rests on 211 (iii), i.e. on B's hypotheses for the area term; the closer now lists that input next to differentiability. Label `sec:status-B` re-verified (appH:2885 PRE); `\\ref` count 3 -> 4. |
| F5 | minor | (iii): "maps a **distribution** supported on ... to **distributions** supported on ..." | An L^2 vector has no hyperplane support; the argument and the following sentence are about distributions. |
| F6 (optional) | minor | Taken. Generic weight letter v -> u (Xi_u, u(y)) and r -> r_b (ratio with b_J), in (i) only (6 sub-edits F6a-f). | 210 uses v = +-b and 210 (iv) uses r with v_J (opposite sign on v = -b pairs). r_b names the b_J-ratio explicitly. u occurs nowhere else in the payload; no collision. The title "on the range of P_omega" is kept (no action required; the closer records the cutoff and (ii) defines P-hat_eps). |

Consequences checked:
- The F2 and F3 narrowings move claim 7 from "conditional (differentiability; B's hypotheses)" to "conditional (cover-integral prescription; differentiability; B's hypotheses)" and restrict its weight statement for q_2 != 0 to the slice data (claims table updated: 7, 7a, 7b).
- The math pass's finding that 209 (vi), 210 and 211 need no supplement, and ch06 L162-164 no change, is unaffected (r2 only narrows).
- `verify_298.py` is unchanged and needs no new check: F1 turns the uncovered implication into a hypothesis; F3's restriction is the one-line identity above; F2/F4 are tiering; F5/F6 wording. The generator re-asserts the pins SUMMARY 46 PASS / 79 PASS.
''')

rep("  - The flow part of the cut change is still realized on a transported slice {x^2 = 2 eps h̄ b_2}.\n",
    "  - The flow part of the cut change is still realized on a transported slice {x^2 = 2 eps h̄ b_2}, with the replica traces on the image of R taken to be the cover integrals branched along the displaced edge (a prescription, F2); these equal the pulled-back data on the fixed cover exactly. For q_2 ≠ 0 the frozen h̄ reproduces kappa only on pairs with midpoint on Pi (F3), so this is the flow of the slice data.\n")
rep("  - So along the flow part the mode acts as its projection b − b_2 e_2 onto Pi. Item 211 (iii) then applies, and the L_UV^2 term is that of 1_{R_eps}(J).\n",
    "  - So along the flow part the mode acts as its projection b − b_2 e_2 onto Pi. Item 211 (iii) then applies, and the L_UV^2 term is that of 1_{R_eps}(J) under B's hypotheses for the area term (F4).\n")
rep("- **b_2 = 0 (q_1 = 0).** The slice, the canonical momenta and the Gaussian state on the range of the first-order cut are constructed exactly.\n",
    "- **b_2 = 0 (q_1 = 0).** The slice, the canonical momenta and the Gaussian state on the range of the first-order cut P-hat_eps = O_eps 1_R O_eps^T are constructed exactly, for a bounded real antisymmetric Xi acting at fixed x^2 (F1), e.g. Xi_h.\n")
rep("- d/deps [J^X_2, P_omega] = Xi_v, with v = ½ cos(q·y)(chi(y+b) − chi(y))(zeta^2 − b_2 r).\n",
    "- d/deps [J^X_2, P_omega] = Xi_u, with u = ½ cos(q·y)(chi(y+b) − chi(y))(zeta^2 − b_2 r_b) (r2 notation, F6).\n")

rep("- Xi_v := M_v S_b − S_{−b} M_v (211 (ii)).\n",
    "- Xi_v := M_v S_b − S_{−b} M_v (211 (ii)). In the r2 payload the generic letter is u (Xi_u) and the b_J-ratio is r_b (F6); the derivation below keeps the r1 letters v, r.\n")
rep("The setup is a bounded real antisymmetric Xi with [Xi, 1_R] = T_w. Xi_h with b in Pi is fibred, so [Xi, M_{y_2}] = 0 and O_eps acts on each slice.\n",
    "The setup is a bounded real antisymmetric Xi acting at fixed x^2 with [Xi, 1_R] = T_w (r2, F1: acting at fixed x^2 is a hypothesis, not a consequence of [Xi, 1_R] = T_w, which fixes Xi only modulo operators commuting with 1_R). Xi_h with b in Pi is fibred, so [Xi, M_{y_2}] = 0 and O_eps acts on each slice.\n")
rep("   - The flow pulls back the constant-block data, which is smooth on the base. Z_n on the fixed cover with pulled-back data equals Z_n on the cover branched along the flowed edge (diffeomorphism invariance of the heat trace). The pulled-back data need no lift, which avoids the singular lift of a non-tangent field at the branch locus.\n",
    "   - The flow pulls back the constant-block data, which is smooth on the base. Z_n on the fixed cover with pulled-back data equals Z_n on the cover branched along the flowed edge (diffeomorphism invariance of the heat trace). The pulled-back data need no lift, which avoids the singular lift of a non-tangent field at the branch locus.\n"
    "   - (r2, F2) That the replica traces of the vacuum for the image of R *are* these cover integrals is a prescription: B's path-integral reading (L3497-3502) is for regions of Pi, and a Euclidean-displaced surface carries no reflection-positive state. Only the equality of the two cover integrals is exact.\n"
    "   - (r2, F3) With h̄ frozen on Pi, the pair (y, y+b) carries cos(q.y − q_2(y_2 + b_2/2)), equal to cos(q.y) on all pairs iff q_2 = 0; for q_2 ≠ 0 only on pairs with midpoint on Pi. The flow part is then that of the slice data, not of Ṗ_omega off Pi.\n")

rep("| 1 | [J_2, Ṗ_omega] = −b_2 Xi_kappa and d/deps[J^X_2, P_omega] = Xi_v, on lines | established (exact identity; finite-matrix check) |\n| 2 | Compatibility iff zeta^2 = b_2 r;",
    "| 1 | [J_2, Ṗ_omega] = −b_2 Xi_kappa and d/deps[J^X_2, P_omega] = Xi_u, on lines | established (exact identity; finite-matrix check) |\n| 2 | Compatibility iff zeta^2 = b_2 r_b;")
rep("| 4 | b_2 = 0: slice = zero set of J_2, alpha_eps CCR automorphism, range algebra alpha_eps(A^J_R), symplectic complement, restricted covariance O^T C O | established (exact, bounded Xi) |\n",
    "| 4 | b_2 = 0: slice = zero set of J_2, alpha_eps CCR automorphism, range algebra alpha_eps(A^J_R), symplectic complement, restricted covariance O^T C O | established (exact, for bounded Xi acting at fixed x^2 - a hypothesis per F1, satisfied by Xi_h with b_2 = 0) |\n")
rep("| 6 | b_2 ≠ 0 support obstruction in class (H) | established (bounded no-go, class (H)) |\n",
    "| 6 | b_2 ≠ 0 support obstruction in class (H), stated for distributions (F5) | established (bounded no-go, class (H); kinematic only, silent on Lorentzian time-slice carriers) |\n")
rep("| 7 | Flow part on the transported slice; time component P-inert for every T_n(s); L_UV^2 term = that of 1_{R_eps}(J) | conditional (differentiability of replica data; B's hypotheses for the area term; 211 (iii) for b_Π) |\n",
    "| 7a | Cover integral branched along the displaced edge = cover integral along ∂R with pulled-back data | established (diffeomorphism invariance of the heat trace) |\n"
    "| 7 | Replica traces on the image of R are the cover integrals of 7a; flow part on the transported slice; time component P-inert for every T_n(s); L_UV^2 term = that of 1_{R_eps}(J) | conditional (cover-integral prescription, F2; differentiability of replica data; B's hypotheses for the area term, F4; 211 (iii) for b_Π) |\n"
    "| 7b | For q_2 ≠ 0 the frozen-h̄ Xi_h reproduces kappa only on pairs with midpoint on Pi | established (one-line identity, F3); limits claim 7 to the slice data for q_2 ≠ 0 |\n")

s = p.index('```latex\n') + len('```latex\n')
e = p.index('```\n', s)
p = p[:s] + src + p[e:]
rep("- **Payload.** `payload_appH_r1.crlf.tex` (source `payload_src_appH_r1.tex`, LF).\n  - Labels used: `sec:status-B` (def appH:2885) and `ass:emergent-op` (def ch08:288), both verified with label_index. There are no new labels.\n",
    "- **Payload.** `payload_appH_r2.crlf.tex` (source `payload_src_appH_r2.tex`, LF; built from the r1 source by the edit list in `make_payload_r2.py`, diff in `diff_r1_r2.txt`).\n  - Labels used: `sec:status-B` (def appH:2885; now referenced twice, F4) and `ass:emergent-op` (def ch08:288), both verified with label_index. There are no new labels.\n")

rep("- **`make_payload_r1.py`.** Generator output is in `make_payload_r1.out`.\n- **`cert-r1.log`.** Out-of-repo compile certificate.\n",
    "- **`make_payload_r2.py`.** r2 generator: applies the F1-F6 edit list to the r1 source (each exactly once, with an edit-uniqueness control), writes `payload_src_appH_r2.tex` and `diff_r1_r2.txt`, then pins PRE, anchor and context, runs the kit guards and the package guards with their positive controls (incl. backslash survival and a backslash-count balance r1 + edits = payload), and splices. Output in `make_payload_r2.out`.\n"
    "- **`cert-r2.log`.** Out-of-repo compile certificate of the r2 spliced file.\n"
    "- **`build_proposal_r2.py`.** Builds this file from proposal-r1.md (exactly-once edits; latex block = r2 source; generator/cert output pasted verbatim).\n"
    "- r1 artefacts (`make_payload_r1.py/.out`, `payload_*_r1*`, spliced-r1, `cert-r1.log`) are kept unchanged for audit.\n")
rep('python proposals/298-a-pomega-slice-momenta-state/make_payload_r1.py\npython scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/298-a-pomega-slice-momenta-state/appH-microscopic-proofs-spliced-r1.tex --probe "The slice, the momenta and the state on the range"\n',
    'python proposals/298-a-pomega-slice-momenta-state/make_payload_r2.py\npython scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/298-a-pomega-slice-momenta-state/appH-microscopic-proofs-spliced-r2.tex --probe "The slice, the momenta and the state on the range" --probe "acting at fixed"\n')
rep("- **A3:** [J^X_2, P]' = Xi_v, ≤ 8e-14.\n", "- **A3:** [J^X_2, P]' = Xi_v (payload: Xi_u), ≤ 8e-14.\n")
gs = p.index('Generator lines (verbatim from `make_payload_r1.out`):')
ge = p.index('## Decisions Taken')
gen = open('make_payload_r2.out', encoding='ascii').read()
cert = open('cert-r2.log', encoding='ascii').read()
p = (p[:gs] + 'Expected r2 invariants: INS b8a094acb8592b08022b8946412c747276a83d4e / 8818 B (CRLF=49); '
     'POST adf257f5dc69c9f31a2ed87486ab51e5bb4ec073 / 1699024 B; r2 source 04c107a353bc627f49f271ba6ff95bd95913f94c / 8768 B; '
     'backslashes 570 + 18 = 588; CERT PASS with 0 Overfull >2pt.\n\n'
     'Generator output (verbatim, `make_payload_r2.out`):\n```\n' + gen + '```\n\n'
     'Certificate (verbatim, `cert-r2.log`):\n```\n' + cert + '```\n\n' + p[ge:])

rep("- **D4. Not constructing omega_eps here.**",
    "- **D5 (r2). F1-F5 applied verbatim; F6 taken.** No error found in any replacement (reasons in the response table). F6: renaming to u, r_b removes the clash with 210's v = ±b and 210 (iv)'s r at no risk (local symbols only, no label). Title kept: it names the object (range of the first-order cut) and the body defines P-hat_eps precisely. Rejected: a new numerical check for F1/F3, since F1 is now a hypothesis and F3 is a one-line identity recorded above, so a script would test nothing new.\n- **D4. Not constructing omega_eps here.**")

rep("- **3(a) full scan:** the payload adds no labels, no citations and no status tokens, and it touches only the appH insertion point.\n",
    "- **3(a) full scan:** the payload adds no labels, no citations and no status tokens, and it touches only the appH insertion point.\n"
    "- **r2:** the changes are exactly the 11 exactly-once edits listed in `diff_r1_r2.txt` (F1-F5 verbatim, F6a-f notation). Please check that the F6 rename u/r_b is complete (no residual v/r in (i)) and that the F3 clause is consistent with the q_2 = 0 statement on ad_1 in (ii).\n")

open('proposal-r2.md', 'w', encoding='utf-8', newline='\n').write(p)
print('proposal-r2.md written, %d chars' % len(p))
