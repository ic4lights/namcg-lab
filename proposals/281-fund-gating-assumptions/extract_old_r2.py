"""Package 281 r2 - extract the OLD texts of every edit from the pinned live PREs (LF-normalised).

Each spec: (edit id, file, first line, last line, start marker, end marker). The OLD text is the slice of
lines [first, last] (1-based, LF-joined) from the first occurrence of the start marker to the end of the
end marker. Written to payload_src_r2/<id>.old.tex (LF, UTF-8, no BOM). Mechanics only.
"""
import os, sys, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
PINS = {
    'chapters/ch06-entanglement-equilibrium.tex': ('d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d', 23022),
    'chapters/ch07-massless-tensor.tex': ('df37ddd3e8ac00ebef812486a60dbd63407bda7b', 28725),
    'chapters/ch17-agenda.tex': ('76e2d8bfbb938631eae3295fa3caef30097e6e34', 39763),
    'chapters/appH-microscopic-proofs.tex': ('b498394c6f3d68a5495500220b8ecb01421519dd', 1578367),
}
C6, C7, C17, AH = list(PINS)
SPECS = [
    ('E01', C6, 127, 130, 'In Presentation~A they', r'of Assumption~\ref{ass:dictionary}.'),
    ('E02', C6, 318, 324, r'    \item it preserves', r'  \end{enumerate}'),
    ('E03', C6, 330, 330, r'\(m_T=0\), that is', 'block alone.'),
    ('E04', C6, 504, 509, 'Chapter~7 substitutes', r'forces \(m_T=0\),'),
    ('E05', C7, 10, 11, r'  \item substitute a compactly', r'\(m_T^2\) appears;'),
    ('E06', C7, 47, 52, 'Einstein-operator terms of the two sides cancel', r'(Proposition~\ref{prop:mT-onshell}).'),
    ('E07', C7, 270, 286, r'\begin{lemma}[Arbitrary', r'\end{proof}'),
    ('E08', C7, 358, 360, '  The tensor block is not the zero field', r'Hence \(m_T^2=0\).'),
    ('E09', C7, 438, 452, '  For existence, take', '  the stated properties.'),
    ('E10', C7, 462, 462, r'\(\chi T^0_{\mu\nu}\) of the proof', 'of the proof has'),
    ('E11', C7, 474, 475, 'variations of the state give', 'does not impose this restriction.'),
    ('E12', C7, 597, 600, r'  \item \textbf{Why compact support.}', 'by using wave packets?'),
    ('E13', C17, 129, 129, 'hypothesis from a theory', 'A replica'),
    ('E14', AH, 2934, 2935, r'Its projections are those of the commuting', r'Section~\ref{sec:ch6-modular};'),
    ('E15', AH, 4767, 4767, 'and the fixed-volume variations of the tensor block,', r'Equation~\eqref{eq:deltaA-G}'),
    ('E16', AH, 4767, 4767, 'it equates the coefficient of the quadratic term', 'coefficient of the area term.'),
    ('E17', AH, 8322, 8326, 'spectral projections of the coordinate operators', 'and for quadratic fluctuations'),
]


def main():
    out = os.path.join(HERE, 'payload_src_r2')
    for f, (h, n) in PINS.items():
        b = open(os.path.join(ROOT, f), 'rb').read()
        assert hashlib.sha1(b).hexdigest() == h and len(b) == n, 'PRE pin mismatch ' + f
    for eid, f, a, z, s, e in SPECS:
        lines = open(os.path.join(ROOT, f), 'rb').read().decode('utf-8').replace('\r\n', '\n').split('\n')
        block = '\n'.join(lines[a - 1:z])
        i = block.index(s)
        j = block.index(e, i) + len(e)
        old = block[i:j]
        open(os.path.join(out, eid + '.old.tex'), 'w', encoding='utf-8', newline='\n').write(old)
        print(eid, f.split('/')[-1], 'L%d-%d' % (a, z), len(old), 'chars')


if __name__ == '__main__':
    main()
