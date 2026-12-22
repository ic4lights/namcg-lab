import sys
D = sys.argv[1]
src = open(D + 'payload_src_r1.tex', 'rb').read().decode('ascii')
def rep(old, new):
    global src
    assert src.count(old) == 1, old
    src = src.replace(old, new)
# S1 (with "At infinite matrix size" for "At N=\infty": N is the number operator in this paragraph)
rep(r"""The cover of
\(\operatorname{Tr}\rho_D^n\) with a matrix realisation in this appendix is the coordinate matrix \(w\) of the
paragraph on the R\'enyi trace of the constant-\(\Theta\) state, for the scalar, ghost, \(a^3\) and \(a^4\)
components;""", r"""At infinite matrix size
the matrix realisation of a replica of \(\operatorname{Tr}\rho_D^n\) recorded in this appendix is the coordinate
matrix \(w\) of the paragraph on the R\'enyi trace of the constant-\(\Theta\) state, which realises
\((\operatorname{Tr}\rho_D^n)^n\) for the scalar, ghost, \(a^3\) and \(a^4\) components;""")
# S2
rep(r"""gives the \(n^2\) copies of the normalisation. The tip of
this cover is therefore carried by a displacement""", r"""gives the \(n^2\) copies of the \(n=1\) operator subtracted in that paragraph.
The difference \(A(w)-\mathbb I_{n^2}\otimes A(X)\), which takes the place of \((\tfrac1n-n)\tilde P_n\) in the
paragraph on the normalisation and is not supported at the tip, is therefore carried by a displacement""")
# S4
rep(r"""Every function \(\operatorname{Tr}f(A(Y))\) of the spectrum is unchanged under""",
    r"""The heat trace \(\operatorname{Tr}e^{-tA(Y)}\) is unchanged under""")
rep(r"""so the first variation of such a function at \(X\)
vanishes along every displacement of finite support.""", r"""so its first variation
\(-t\operatorname{Tr}\bigl(e^{-tA(X)}DA(X)[v]\bigr)\), which is finite for \(v\) of finite support, vanishes along
every displacement of finite support.""")
# S5
rep(r"""the transported part of the
tip contributes no constant""", r"""within these checks the
transported part contributes no constant""")
rep(r"""The exact difference converges as \(K\) grows, so""", r"""Within these checks the exact difference converges as
\(K\) grows, so""")
# S6
rep(r"""Its constant is the
regular-branch value \(-a(1-a)/2\) recorded in the paragraph on the R\'enyi trace, whose part \(-|a|/2\) is not
analytic at \(a=0\), and""", r"""With the sum over \(\ell\) as
for the commutative cone its constant is the regular-branch value \(-\lvert a\rvert(1-\lvert a\rvert)/2\), the
summand at \(a=k/n\) of the column sum of the paragraph on the R\'enyi trace, which is not analytic at \(a=0\), and""")
# F8 + two-sided block (record sentence, minimal)
rep(r"""of
the paragraph on the R\'enyi trace. The entropy of this cover""", r"""of
the paragraph on the R\'enyi trace. Within these checks the coefficient of \(\ln K\) is \(-(c_s-c_r)^2/4\) for the
block with offsets \(1+c_r\) and \(1+c_s\), so the continued first-order response carries
\(\tfrac1{24}(\tfrac1n-n)\ln K\) per column, to which \(1-n\partial_n\) at \(n=1\) assigns \(\tfrac1{12}\ln K\) per
component. The entropy of this cover""")
# S7
rep(r"""The area term is carried by the twist between sheets, beyond first order in the displacement of
the background.""", r"""The area term is carried by the twist between sheets and is not produced at first order in the
displacement of the background.""")
# S8 (with "infinite matrix size" for "N=\infty")
rep(r"""These statements are for the constant-\(\Theta\) state,""",
    r"""These statements are for infinite matrix size with \(K\) Fock states kept, the
constant-\(\Theta\) state,""")
rep(r""", the ghost weighting, the fixed-volume class or
Assumption~\ref{ass:EE}.""", r""", the ghost weighting or the fixed-volume class, and they
do not derive Assumption~\ref{ass:EE}.""")
open(D + 'payload_src_r2.tex', 'wb').write(src.encode('ascii'))
print('written', len(src))
