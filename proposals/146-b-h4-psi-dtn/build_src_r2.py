"""Item 146 r2: build payload_src_r2.tex from payload_src_r1.tex by the review-r1 replacements (Findings 1-5).
Run from the repo root: python proposals/146-b-h4-psi-dtn/build_src_r2.py
Also writes make_payload_r2.py from make_payload_r1.py (r2 filenames only; r1 files are not touched)."""
H = 'proposals/146-b-h4-psi-dtn/'
s = open(H + 'payload_src_r1.tex', 'rb').read()
R = [
    # Finding 5
    (rb'A linear change of the fields of a half-space that is the identity on the slice leaves \(Q\) unchanged,',
     rb'An invertible linear change of the fields of a half-space that is the identity on the slice leaves \(Q\) unchanged when the action is composed with it,'),
    # Finding 1, option (a)
    (rb'\emph{First-order area response.} Let \(\rho_D\) be the reduced density matrix of the state prepared by \(H_-\): the integral over \(H_-\) glued to its image under the reflection of the chart, the components \(a^\mu\) identified across the slice. Then',
     rb'\emph{First-order area response.} Let \(\rho_D\) be the reduced density matrix of the state prepared by \(H_-\), with the reflection \(P\) of the preceding paragraph: the integral over \(H_-\) glued to its image under \(P\). Then'),
    (rb'The same holds for the gluing twisted by the reflection of the matrix index, which is diagonal in the fibre, and for',
     rb'The same holds for the reflection of the chart alone, with the components \(a^\mu\) identified across the slice, and for'),
    # Finding 3
    (rb'for every rotation-invariant \(\varpi\) and every sector',
     rb'for every rotation-invariant \(\varpi\) with \(\delta\rho=0\) and every sector'),
    # Finding 4
    (rb'the factor four,', rb'the factor given by the dimension of the fibre,'),
    # Finding 2
    (rb'A contribution to \(c_A-c_T\) from the state therefore requires one of the ingredients excluded here: a gluing that rotates the fibre, edge data of the gauge sector at \(\Sigma\), an unperturbed operator whose heat kernel is not diagonal in the fibre (nonconstant backgrounds), or second order in \(\varepsilon\).',
     rb'A contribution to \(c_A-c_T\) from the state therefore requires an ingredient outside this class, for instance a gluing that rotates the fibre, edge data of the gauge sector at \(\Sigma\), an unperturbed operator whose heat kernel is not diagonal in the fibre (nonconstant backgrounds, or \(\alpha\neq1\)), second order in \(\varepsilon\), Moyal corrections or the measure of the matrix integral.'),
]
for old, new in R:
    assert s.count(old) == 1, old[:60]
    s = s.replace(old, new)
open(H + 'payload_src_r2.tex', 'wb').write(s)
g = open(H + 'make_payload_r1.py', encoding='utf-8').read()
g = g.replace('Item 146 r1 payload generator', 'Item 146 r2 payload generator')
g = g.replace("'payload_src_r1.tex'", "'payload_src_r2.tex'").replace("'insert-r1.tex'", "'insert-r2.tex'")
g = g.replace("'appH-spliced-r1.tex'", "'appH-spliced-r2.tex'").replace('make_payload_r1.py', 'make_payload_r2.py')
g = g.replace('loads payload_src_r1.tex', 'loads payload_src_r2.tex').replace('insert-r1.tex,\nappH-spliced-r1.tex', 'insert-r2.tex,\nappH-spliced-r2.tex')
assert "'payload_src_r2.tex'" in g and "'insert-r2.tex'" in g and "'appH-spliced-r2.tex'" in g
open(H + 'make_payload_r2.py', 'w', encoding='utf-8', newline='\n').write(g)
print('payload_src_r2.tex', len(s), 'B; make_payload_r2.py written')
