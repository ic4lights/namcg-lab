r"""Record the ch17 L375-393 read in proposal-r1.md (exact-once replacements)."""
P = 'proposals/183-a-rank4-k0-noncentral-theta/proposal-r1.md'
s = open(P, encoding='utf-8').read()
R = [
    ("  - ch17 L375–393 was not re-read in full this round; the digest and the ledger agree on A's label.\n",
     "  - ch17 L375–393 (read) states \"OPEN; CRITICAL PATH for the matrix-derived label\". It requires a derivation to specify the Hilbert space, Weyl map, continuum limit and the error at each order in Θ (eq:dict-again). This is consistent with the ledger; ch17 carries no completion word there, and the ledger's is PROGRAMME CONDITIONAL.\n"),
    ("- **ch03** L99–191: def:matrix-coords, eq:NC, eq:Smatrix, def:matrix-coords-ext.\n",
     "- **ch03** L99–191: def:matrix-coords, eq:NC, eq:Smatrix, def:matrix-coords-ext.\n"
     "- **ch17** L375–393: Problem A, eq:dict-again.\n"),
    ("Not read this round:\n- ch17 L375–393 (the label is taken from the appH ledger and the digest);\n- review-182-r1 in full.\n",
     "Not read this round: review-182-r1 in full (its avenues are quoted in review-182-r2 and in frontier post106).\n"),
]
for a, b in R:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open(P, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
