"""Item 141 r2: derive payload_src_r2.tex from payload_src_r1.tex (review-r1 N1, N2, N3, N5; wording only)
and make_payload_r2.py from make_payload_r1.py. Run from repo root:
    python proposals/141-b-nonconstant-f-n1/build_r2.py
Each replacement must match exactly once."""
F = 'proposals/141-b-nonconstant-f-n1/'
s = open(F + 'payload_src_r1.tex', 'rb').read()
reps = [
    # N1
    (rb"\(\alpha=1\), the \(\LUV^2\) term with one proper-time limit per operator, and the wedge of the preceding paragraph, but take",
     rb"\(\alpha=1\) and the \(\LUV^2\) term with one proper-time limit per operator, but take"),
    # N3
    (rb"for constant \(F\) it is the Bisognano--Wichmann statement of the preceding paragraph.",
     rb"for constant \(F\) and \(b\) it is the Bisognano--Wichmann statement of the preceding paragraph."),
    # N2
    (rb"The cone is carried by the replica and not by \(\Theta\), as in the family \(f=\lvert z\rvert^{n-1}\), and \(\ln\rho\) carries no flux through \(\Sigma\), as in the smooth first-order cone, so",
     rb"The cone is carried by the replica, not by \(\Theta\) as in the family \(f=\lvert z\rvert^{n-1}\), and \(\ln\rho\) carries no flux through \(\Sigma\), unlike the smooth first-order cone, so"),
    # N5 (optional, taken)
    (rb"profiles even in \(x^2\), and, for nonradial profiles, first order in \(\varepsilon\).",
     rb"profiles even in \(x^2\), for nonradial profiles first order in \(\varepsilon\), and, for the boost and its Killing flow, the Lorentzian section of Assumption~\ref{ass:lorentzian}."),
]
for a, b in reps:
    assert s.count(a) == 1, (s.count(a), a[:70])
    s = s.replace(a, b)
open(F + 'payload_src_r2.tex', 'wb').write(s)
print('payload_src_r2.tex written, 4 replacements, bytes=%d' % len(s))

g = open(F + 'make_payload_r1.py', 'r').read()
g = g.replace("payload_src_r1.tex", "payload_src_r2.tex")
for old in ("appH-spliced-r1.tex", "namcg-spliced-r1.bib", "insert-r1.tex"):
    g = g.replace(old, old.replace('r1', 'r2'))
g = g.replace('Item 141 r1 payload generator', 'Item 141 r2 payload generator (review-r1 N1-N3, N5; bib entries unchanged, read from bib-insert-r1.bib)')
g = g.replace('make_payload_r1.py', 'make_payload_r2.py')
a = g.index("open(FOLDER + '/bib-insert-crlf-r1.bib'")
b = g.index("print('INS")
g = g[:a] + (
    "crlf_entries = b''.join((b'\\r\\n' if k else b'') + e for k, e in enumerate(parts))\n"
    "open(FOLDER + '/bib-insert-crlf-r2.bib', 'wb').write(crlf_entries)\n"
    "assert bibpost == bib + b'\\r\\n' + crlf_entries, 'CRLF bib output != POST - PRE - CRLF'\n"
    "print('BIB CRLF form (generator output) sha1=%s bytes=%d == POST bib minus PRE minus CRLF' % (pk.sha1(crlf_entries), len(crlf_entries)))\n"
) + g[b:]
assert 'payload_src_r1' not in g and 'spliced-r1' not in g and "'/insert-r1" not in g
open(F + 'make_payload_r2.py', 'w', newline='\n').write(g)
print('make_payload_r2.py written')
