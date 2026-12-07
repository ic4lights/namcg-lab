r"""Edit table for item 181 r1. OLD/NEW are LF raw strings; edit181_r1.py converts to CRLF bytes.
Each OLD must occur exactly once in its PRE file. STALE lists text that must be absent from POST."""

EDITS = [
    # N1: appF eq:appF-Tent sign/time-integral correction (agree with ch11 eq:Tent-var)
    ('chapters/appF-field-equation.tex', 'N1',
     r"""  T_{\mu\nu}^{\mathrm{ent}}
  =-\frac{2}{\sqrt{-g}}
   \frac{\delta U_{\mathrm{ent}}[I(A:B)]}{\delta g^{\mu\nu}}
  =T_{\mu\nu}^{\mathrm{ent,rev}}
   +T_{\mu\nu}^{\mathrm{ent,irrev}}.
\end{equation}
""",
     r"""  T_{\mu\nu}^{\mathrm{ent}}
  =-\frac{2}{\sqrt{-g}}
   \frac{\delta S_{\mathrm{ent}}[g]}{\delta g^{\mu\nu}}
  =T_{\mu\nu}^{\mathrm{ent,rev}}
   +T_{\mu\nu}^{\mathrm{ent,irrev}},
\end{equation}
with \(S_{\mathrm{ent}}[g]=-\int\mathrm{d}t\,U_{\mathrm{ent}}[g]\) as
in~\eqref{eq:Tent-var}.
"""),
    # C1 (+ N1 sibling clause): ch06 conservation pointer
    ('chapters/ch06-entanglement-equilibrium.tex', 'C1',
     r"""\(\Tent_{\mu\nu}\) by the same rule as~\eqref{eq:T-def}. Whether
\(\nabla^\mu\Tent_{\mu\nu}=0\) holds on shell is not automatic from
the sign of \(\lambda\). It is a calculation, reserved for Chapter~11.
""",
     r"""\(\Tent_{\mu\nu}\) by the same rule as~\eqref{eq:T-def}, applied to
\(S_{\mathrm{ent}}=-\int\mathrm{d}t\,U_{\mathrm{ent}}\) as
in~\eqref{eq:Tent-var}. Whether
\(\Tent_{\mu\nu}\) enters a conserved total stress is not automatic
from the sign of \(\lambda\). Theorem~\ref{thm:conservation} gives
only joint conservation with the matter and tensor stresses, not
\(\nabla^\mu\Tent_{\mu\nu}=0\) separately.
"""),
    # C2: ch16 heading
    ('chapters/ch16-falsifiers.tex', 'C2',
     r"""\paragraph{Non-conservation of the extra stress.}
""",
     r"""\paragraph{Extra stress outside a conserved total.}
"""),
    # N9: appD citation
    ('chapters/appD-empirical.tex', 'N9',
     r"""McGaugh, Lelli \& Schombert (2016). Appendix~\ref{app:status}
""",
     r"""McGaugh, Lelli \& Schombert (2016)~\cite{McGaugh2016}.
Appendix~\ref{app:status}
"""),
    # N5: ch02 unidentified note + overstatement of Chapter 11
    ('chapters/ch02-preliminaries.tex', 'N5a',
     r"""Making this remark precise is the content of
Theorem~2 in the ultraviolet note, rewritten as a textbook proof in
Chapter~11.
""",
     r"""Chapter~\ref{ch:conservation} makes this remark precise only in
part: under its hypotheses, Theorem~\ref{thm:conservation} gives
joint conservation of the total stress, not separate conservation
of the entropic stress.
"""),
    # N5: ch04 unidentified note
    ('chapters/ch04-vierbein-emergence.tex', 'N5b',
     r"""Write the field in polar form, as in the ultraviolet note,
""",
     r"""Write the field in polar form,
"""),
    # N3: appC garbled toy-potential sentence
    ('chapters/appC-integrator.tex', 'N3',
     r"""because the Newtonian force is minus the gradient of
\(U_{\mathrm{N}}=-\Geff\)-less toy potential
\(-G_{\mathrm{toy}}M\mu/d\). Therefore
""",
     r"""because the Newtonian force is minus the gradient of the toy
potential \(U_{\mathrm{N}}=-G_{\mathrm{toy}}M\mu/d\). Therefore
"""),
]

# text that must not survive in POST (stale-text controls)
STALE = {
    'chapters/appF-field-equation.tex': [r"\delta U_{\mathrm{ent}}[I(A:B)]"],
    'chapters/ch06-entanglement-equilibrium.tex': [r"reserved for Chapter~11", r"holds on shell is not automatic"],
    'chapters/ch16-falsifiers.tex': [r"Non-conservation of the extra stress"],
    'chapters/appD-empirical.tex': [r"(2016). Appendix"],
    'chapters/ch02-preliminaries.tex': [r"ultraviolet note", r"Theorem~2 in"],
    'chapters/ch04-vierbein-emergence.tex': [r"ultraviolet note"],
    'chapters/appC-integrator.tex': [r"-less toy potential"],
}
