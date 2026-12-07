r"""One-shot repair of make181.py section 3 (heredoc ate backslashes). Run once from anywhere."""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'make181.py')
s = open(p, encoding='ascii').read()
pairs = [
    (r"""re.findall(rb'\(?:ref|eqref|autoref|cref)\{([^}]*)\}', data) if l not in labels]""",
     r"""re.findall(rb'\\(?:ref|eqref|autoref|cref)\{([^}]*)\}', data) if l not in labels]"""),
    (r"""re.findall(rb'\cite[tp]?\*?(?:\[[^\]]*\])*\{([^}]*)\}', data):
        bad +=""",
     r"""re.findall(rb'\\cite[tp]?\*?(?:\[[^\]]*\])*\{([^}]*)\}', data):
        bad +="""),
    (r"""+ b'\ref{no-such-label-181}')""", r"""+ rb'\ref{no-such-label-181}')"""),
    (r"""+ b'\cite{NoSuchKey181}')""", r"""+ rb'\cite{NoSuchKey181}')"""),
    (r"""print('REFS/CITES resolved in all POST files; CTRL-FIRED injected unknown \ref and \cite detected')""",
     r"""print(r'REFS/CITES resolved in all POST files; CTRL-FIRED injected unknown \ref and \cite detected')"""),
]
for a, b in pairs:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open(p, 'w', encoding='ascii', newline='\n').write(s)
print('fixed')
