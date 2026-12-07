# one-off fixer (second): cites the equivalent form of hypothesis (b) and the correspondence for the
# counterexamples; updates the citation count pinned in make179.py; run once
import os
D = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(D, 'emit179_r1.py')
s = open(p, encoding='utf-8').read()
reps = [
    (r"""the modular group is \(e^{tE_0}\), and a cyclic subspace is mapped into the standard subspace by an identity neighbourhood; \(\pi\) is injective.""",
     r"""the modular group is \(e^{tE_0}\), and a cyclic subspace is mapped into the standard subspace by an identity neighbourhood, which is the equivalent form of the regularity hypothesis in~\cite[Remark~3.2]{MorinelliNeeb2023Euler}; \(\pi\) is injective."""),
    (r"""so standard subspaces with modular groups \(e^{tE_1}\), \(e^{tcE_0}\) or \(e^{tE_2}\) exist,""",
     r"""so standard subspaces with modular groups \(e^{tE_1}\), \(e^{tcE_0}\) or \(e^{tE_2}\) exist by the same correspondence,"""),
]
for a, b in reps:
    assert s.count(a) == 1, a[:50]
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8', newline='\n').write(s)
q = os.path.join(D, 'make179.py')
t = open(q, encoding='utf-8').read()
a = 'and len(cites) == 4'
assert t.count(a) == 1
t = t.replace(a, 'and len(cites) == 5')
a2 = r"""       rb'\cite[Theorem~3.1]{MorinelliNeeb2023Euler}',"""
assert t.count(a2) == 1
t = t.replace(a2, a2 + "\n" + r"""       rb'\cite[Remark~3.2]{MorinelliNeeb2023Euler}',""")
open(q, 'w', encoding='utf-8', newline='\n').write(t)
print('fixed')
