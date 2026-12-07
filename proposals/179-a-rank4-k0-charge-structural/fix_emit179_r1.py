# one-off fixer for emit179_r1.py: splits two inline formulas over the 90-byte inline limit; run once
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'emit179_r1.py')
s = open(p, encoding='utf-8').read()
reps = [
    (r"""also \(\pi(g)\bigl(\mathcal L_{\mathrm c}\oplus\pi(0,-1)\mathcal L_{\mathrm c}\bigr)\subset\mathcal L_{\mathcal H}\) for \(g\in\mathcal O\).""",
     r"""every \(\pi(g)\) with \(g\in\mathcal O\) maps \(\mathcal L_{\mathrm c}\oplus\pi(0,-1)\mathcal L_{\mathrm c}\) into \(\mathcal L_{\mathcal H}\)."""),
    (r"""For \(g\in\mathcal O\cap G_-\), \(\Gamma_{\mathrm F}(\pi(g))\mathcal M_0\Gamma_{\mathrm F}(\pi(g))^*=\mathcal M(\pi(g)\mathcal L)\) contains \(\mathcal M(\mathcal L_{\mathrm c})\), because""",
     r"""For \(g\in\mathcal O\cap G_-\), the algebra \(\Gamma_{\mathrm F}(\pi(g))\mathcal M_0\Gamma_{\mathrm F}(\pi(g))^*\) equals \(\mathcal M(\pi(g)\mathcal L)\) and contains \(\mathcal M(\mathcal L_{\mathrm c})\), because"""),
]
for a, b in reps:
    assert s.count(a) == 1, a[:50]
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('fixed')
