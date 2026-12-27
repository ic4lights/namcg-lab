#!/usr/bin/env python3
"""Builds proposal-r3.md from proposal-r2.md (exactly-once edits; latex block = r3 source; generator/cert output
pasted verbatim).  Run from this folder after make_payload_r3.py and the cert."""
p = open('proposal-r2.md', encoding='utf-8').read()


def rep(old, new):
    global p
    assert p.count(old) == 1, (old[:60], p.count(old))
    p = p.replace(old, new, 1)


rep('# Proposal 298-a-pomega-slice-momenta-state, round 2\n',
    '# Proposal 298-a-pomega-slice-momenta-state, round 3\n')
rep('## Response to review-math-r1 (F1-F6)\n',
    '## Response to review-r2 (G1, G2)\n\n'
    'review-r2 verdict: ACCEPT WITH REQUIRED REVISIONS (findings G1, G2, both minor). Round 3 applies the three '
    '"Corrected snippet" replacements of review-r2 verbatim to `payload_src_appH_r2.tex`, each exactly once '
    '(asserted in `make_payload_r3.py`). No other payload change was made; the mathematics, the verification scripts '
    'and their outputs are unchanged.\n\n'
    '| Finding | Snippet | Action |\n|---|---|---|\n'
    '| G2 (tier: x^2 is the Euclidean time of B, L3625) | 1 | `(i) \\emph{The time coordinate and the cut.}` -> `(i) \\emph{The Euclidean time and the cut.}` |\n'
    '| G1 (sigma overloaded: symplectic form in (ii) vs graph function in (iii); also B\'s sigma = ln(rho/sqrt G)) | 2 | `\\epsilon\\sigma(y_J)` -> `\\epsilon\\gamma(y_J)` in the transported-slice sentence |\n'
    '| G1 (same; and "(theta_0 dG)^2" read as a square) | 3 | `with \\(\\sigma=-(\\theta_0\\partial G)^2\\) on \\(\\Pi\\)` -> `... \\(\\gamma=...\\) on \\(\\Pi\\), the index \\(2\\) denoting the component along \\(x^2\\)` |\n\n'
    'I agree with both findings. After the edits `\\sigma` occurs 3 times in the payload, all for the symplectic form '
    'of (ii), and `\\gamma` occurs twice, both for the graph function of (iii); `\\gamma` was unused in the payload '
    'and, per review-r2, in appH L2590-3900. `diff_r2_r3.txt` shows exactly the three replacements (3 changed '
    'sentence units, each checked by the generator to equal one snippet substitution). The research-notes line on '
    'transported slices below uses gamma accordingly. Scope note P5-3 needs no text action (review-r2). The batched '
    'ledger follow-ups 1-10 of review-r2 are pre-existing or cross-reference-only and are not part of this package.\n\n'
    '## Response to review-math-r1 (F1-F6) (round 2, kept for audit)\n')
rep('{x^2 = eps sigma(y_J)} is inert.', '{x^2 = eps gamma(y_J)} is inert (r3: gamma, G1).')
a = p.index('```latex\n') + len('```latex\n')
b = p.index('```', a)
old_src = open('payload_src_appH_r2.tex', encoding='ascii').read()
assert p[a:b] == old_src
p = p[:a] + open('payload_src_appH_r3.tex', encoding='ascii').read() + p[b:]
rep('- **Payload.** `payload_appH_r2.crlf.tex` (source `payload_src_appH_r2.tex`, LF; built from the r1 source by the edit list in `make_payload_r2.py`, diff in `diff_r1_r2.txt`).',
    '- **Payload.** `payload_appH_r3.crlf.tex` (source `payload_src_appH_r3.tex`, LF; built from the r2 source by the three review-r2 snippets in `make_payload_r3.py`, diff in `diff_r2_r3.txt`; the r2 build is from r1 by `make_payload_r2.py`, diff `diff_r1_r2.txt`).')
rep('- **`cert-r2.log`.** Out-of-repo compile certificate of the r2 spliced file.\n',
    '- **`cert-r2.log`.** Out-of-repo compile certificate of the r2 spliced file.\n'
    '- **`make_payload_r3.py`.** r3 generator: re-hashes PRE first, applies review-r2 snippets 1-3 to the hash-pinned r2 source (each exactly once, edit-uniqueness control), asserts the diff is exactly these 3 replacements, writes `payload_src_appH_r3.tex` and `diff_r2_r3.txt`, then checks the full anchor (count 1) and its context, runs the kit guards and package guards with positive controls (incl. backslash survival, backslash balance r2 + edits = payload), and splices. Output in `make_payload_r3.out`.\n'
    '- **`cert-r3.log`.** Out-of-repo compile certificate of the r3 spliced file.\n'
    '- **`build_proposal_r3.py`.** Builds this file from proposal-r2.md.\n')
rep('python proposals/298-a-pomega-slice-momenta-state/make_payload_r2.py\npython scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/298-a-pomega-slice-momenta-state/appH-microscopic-proofs-spliced-r2.tex --probe "The slice, the momenta and the state on the range" --probe "acting at fixed"\n',
    'python proposals/298-a-pomega-slice-momenta-state/make_payload_r3.py\npython scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/298-a-pomega-slice-momenta-state/appH-microscopic-proofs-spliced-r3.tex --probe "The slice, the momenta and the state on the range" --probe "The Euclidean time and the cut" --probe "denoting the component along"\n')
rep('Expected r2 invariants:', 'Expected r3 invariants: PRE 3bc5e5b6051d0c31bf5d5f2076e27388fffc354c / 1690206 B; r3 source a4ea85f0c17d0a5d14dc8116b970f79bd9331395 / 8821 B; INS 17e85c7215dcde06cd35acd2b29c80aefe747e91 / 8871 B (CRLF=49); POST 29d16eeef5a06d545306fbe46fc1fc2608a08d5a / 1699077 B; backslashes 588 + 4 = 592; anchor PRE L2855, payload POST L2855-2903; diff_r2_r3.txt 26 lines, 3 replacements; CERT PASS with 0 Overfull >2pt.\n\nSuperseded r2 invariants:')
g = p.index('Generator output (verbatim, `make_payload_r2.out`)')
p = (p[:g] + 'Generator output (verbatim, `make_payload_r3.out`):\n```\n' + open('make_payload_r3.out', encoding='ascii').read()
     + '```\n\nCertificate (verbatim, `cert-r3.log`):\n```\n' + open('cert-r3.log', encoding='ascii').read()
     + '```\n\nr2 outputs (superseded, kept for audit):\n\n' + p[g:])
rep('- **D4. Not constructing omega_eps here.**',
    '- **D6 (r3). Snippets 1-3 of review-r2 applied verbatim, nothing else.** gamma is the least loaded free letter (unused in the payload and appH L2590-3900); "Euclidean time" matches B\'s L3625 tier. Rejected: renaming the symplectic form instead, which would touch three sites rather than two and depart from the reviewed snippet.\n'
    '- **D4. Not constructing omega_eps here.**')
rep('Please check that the F6 rename u/r_b is complete (no residual v/r in (i)) and that the F3 clause is consistent with the q_2 = 0 statement on ad_1 in (ii).',
    'Please check that the F6 rename u/r_b is complete (no residual v/r in (i)) and that the F3 clause is consistent with the q_2 = 0 statement on ad_1 in (ii).\n'
    '- **r3:** the only payload changes are review-r2 snippets 1-3, each exactly once (`diff_r2_r3.txt`). Per review-r2, an r3 check needs only the diff, the new hashes and CERT PASS (0 Overfull >2pt).')
open('proposal-r3.md', 'w', encoding='utf-8', newline='\n').write(p)
print('proposal-r3.md written, %d chars' % len(p))
