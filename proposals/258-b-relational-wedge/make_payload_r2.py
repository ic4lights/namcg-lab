"""Item 258 r2: derive payload_src_r2.tex from payload_src_r1.tex by the gatekeeper's snippets (a)-(d), each exactly once."""
D = 'proposals/258-b-relational-wedge/'
s = open(D + 'payload_src_r1.tex', 'rb').read().decode('utf-8'); assert '\r' not in s
EDITS = [
 ('F1(a)', r"""Such an entropy is extensive, as found for regions of the
fuzzy sphere defined through the symbol map, where it grows linearly in the matrix size~\cite{KarczmarekSabellaGarnier2014}.
The entropy of \(\mathcal A^J_D\) is regulated on the cover by the proper-time limit, not by a truncation of the
matrix basis, and the extensive growth does not arise there.""",
 r"""Such an entropy is extensive, as found on the fuzzy sphere for the polar cap defined through the symbol map, where it
grows linearly in the matrix size~\cite{KarczmarekSabellaGarnier2014}. That cap is the set of matrix elements
\(\lvert m_1\rangle\langle m_2\rvert\) with \(m_1+m_2\) above a threshold, a cut by the Jordan action of a coordinate
matrix, so the extensive growth there is a property of the regulator given by the matrix basis. The form of the
\(\LUV^2\) term of \(\mathcal A^J_D\) above rests on the proper-time limits of the preceding paragraph; whether it
persists when the regulator is supplied by the matrix algebra is not shown."""),
 ('F1(b)', r"""for every smooth bounded \(D\), with no condition relating the size of \(D\) to \(\Theta\).""",
 r"""for every smooth bounded \(D\). The identification needs no condition relating the size of \(D\) to \(\Theta\); that
this term dominates requires the size of \(D\) to be large compared with the inverse proper-time limits."""),
 ('F2(c)', r"""Assumption~\ref{ass:dictionary}, and it realises at this background the cut by spectral projections of the
coordinate matrices in Section~\ref{sec:ch6-modular}.""",
 r"""Assumption~\ref{ass:dictionary}. Its projections are those of the commuting \(J_\mu\), not of the
\(X^\mu\) named in Section~\ref{sec:ch6-modular}; a spectral projection of one \(X^\mu\) on the space on which the
matrices act gives the blocks treated below."""),
 ('F4(d)', r"""entropy of \(\mathcal A^J_D\), summed over the components""", r"""replica entropy of \(\mathcal A^J_D\), summed over the components"""),
 ('F3', r"""1_{D\times\mathbb R}(J_1,J_3,J_4)""", r"""1_D(J_1,J_3,J_4)"""),
]
for tag, old, new in EDITS:
    n = s.count(old); assert n == 1, (tag, n); s = s.replace(old, new); print('%s applied (count 1)' % tag)
OLD = ('at the last doubling. Such an entropy is extensive, as found on the fuzzy sphere for the polar cap defined '
       'through the symbol map, where it\ngrows linearly in the matrix size~')
NEW = ('at the last doubling. Such an entropy is extensive, as found\non the fuzzy sphere for the polar cap defined '
       'through the symbol map, where it grows linearly in the matrix\nsize~')
assert s.count(OLD) == 1; s = s.replace(OLD, NEW); print('reflow (whitespace only) applied (count 1)')
open(D + 'payload_src_r2.tex', 'wb').write(s.encode('utf-8'))
print('wrote payload_src_r2.tex  %d B' % len(s.encode('utf-8')))
