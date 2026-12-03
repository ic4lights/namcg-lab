# check_r2_snippets.py -- item 162 r2 wording-fix proof. (1) The two
# gatekeeper "Corrected snippet" regions occur verbatim-once in insert-r2.
# (2) r2 is obtained from r1 by EXACTLY two byte substitutions (the F1
# deletion and the F2 replacement) and is otherwise byte-identical: apply the
# substitutions to the r1 container and require byte equality with r2.
# (3) Deleted strings are gone; every guard-relevant token is unchanged.
# Run from repo root:
#   python -I proposals/162-a-problem-n-sigma-translation-consumption/check_r2_snippets.py
FOL = 'proposals/162-a-problem-n-sigma-translation-consumption/'
CR = b'\r\n'
ins1 = open(FOL + 'insert-r1.tex', 'rb').read()
ins2 = open(FOL + 'insert-r2.tex', 'rb').read()
for ins in (ins1, ins2):
    assert ins.startswith(b'@@BLOCK-A@@' + CR) and ins.endswith(CR)
blk1, blk2 = ins1[13:-2], ins2[13:-2]

F1_old = b'cocycle label of the Weyl-pair classification, carried by the' + CR
F1_new = b'label of the Weyl-pair classification, carried by the' + CR
F2_old = b'whose derivation is the missing step of Problem~D and'
F2_new = b'whose derivation belongs to Problem~D and'
assert blk1.count(F1_old) == 1 and blk1.count(F2_old) == 1
recon = blk1.replace(F1_old, F1_new).replace(F2_old, F2_new)
assert recon == blk2, 'r2 is NOT r1 with exactly two substitutions'
assert len(blk1) - len(blk2) == 8 + 12

flat = blk2.replace(CR, b'\n')
s1 = (b'coefficient \\(-\\alpha/2\\), while the chart-side \\(\\alpha\\) is the\n'
      b'label of the Weyl-pair classification, carried by the\n'
      b'quantization maps \\(Q_{\\alpha,n}\\).')
s2 = (b'graviton two-point function, a datum of the composite fluctuation\n'
      b'\\(T_{\\mu\\nu}\\) whose derivation belongs to Problem~D and\n'
      b'which the chart family does not supply;')
assert flat.count(s1) == 1, 'F1 snippet not verbatim-once'
assert flat.count(s2) == 1, 'F2 snippet not verbatim-once'
assert flat.count(b'cocycle') == 0
assert flat.count(b'missing step of Problem~D') == 0
# guard tokens and the closing sentence are unchanged between rounds
for tok in [rb'\paragraph{Chart-family labels', rb'Q_{\alpha,n}-Q',
            rb'\(-\ell^3\alpha/2\)', rb'\(+\ell^3n/2\)', rb'\(+\ell^3\alpha/2\)',
            rb'\(-\ell^3n/2\)', rb'\ref{sec:status-A}', rb'\eqref{eq:stelle}',
            rb'\ref{ass:EFT-a2}', rb'\(\LUV\)',
            rb'close nothing in Problem~N.', rb'and no recorded',
            rb'so the deformed densities add no free scale that could',
            rb'carry a region.', rb'recorded entries through']:
    assert blk1.count(tok) == blk2.count(tok) and blk2.count(tok) >= 1, tok
print('R2 SNIPPET CHECK PASS: two-substitution reconstruction exact (-20 B), '
      'snippets verbatim-once, deletions complete, tokens/closer unchanged')
