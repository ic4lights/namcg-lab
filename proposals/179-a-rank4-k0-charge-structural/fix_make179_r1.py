# one-off fixer for make179.py (syntax repair of three literals); run once
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'make179.py')
s = open(p, encoding='utf-8').read()
reps = [
    (r"""               (rb'\mathrm', b'\x0dathrm'[0:0] + b'\rmathrm'[0:0] + b'\mathrm'.replace(b'\\m', b'\r'))):""",
     r"""               (rb'\times', b'\x09imes'), (rb'\bar', b'\x08ar')):"""),
    (r"""       rb'with \(b'"'"rb'=b/\bar a\)',""", r"""       rb"with \(b'=b/\bar a\)","""),
    (r"""rb'\Delta_{\mathcal M}', rb'b'"'"]""", r"""rb'\Delta_{\mathcal M}', rb"(b',1)"]"""),
    (r"""          rb'The holomorphy' [0:0] + rb'whose boundary""", r"""          rb'whose boundary"""),
]
for a, b in reps:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('fixed')
