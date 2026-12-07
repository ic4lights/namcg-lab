m = 'proposals/182-a-rank4-fluct-onepart-intertwiner/make182.py'
t = open(m, 'rb').read()
a = rb"rb'\mathfrak K', rb'\mathfrak h', rb'\mathcal L_{\mathrm P}', rb'S_2', rb'\otimes', rb'R^{\mathsf T}', rb'X^I']"
b = rb"""rb'\mathfrak K', rb'\mathfrak h', rb'\mathcal L_{\mathrm P}', rb'S_2', rb'R^{\mathsf T}']
SAME = [(rb'\otimes', rb'L^2((0,\infty),\mathrm d\zeta_1)\otimes L^2(\mathbb R,\mathrm d\upsilon)'),
        (rb'X^I', rb'\([\hat X^I,\hat X^J]=\mathrm i\Theta^{IJ}\mathbb 1\)')]
for tok, ctx in SAME:
    assert ctx in pre[pre.index(rb'\section{Problem A: matrix-to-modular map}'):pre.index(rb'\section{Problem B: replica Ward identity}')]
    print('reused with the same meaning (tensor product; coordinate matrix with index I of Definition~ref{def:matrix-coords-ext}): %s' % tok.decode())"""
assert t.count(a) == 1
t = t.replace(a, b)
open(m, 'wb').write(t)
print('ok')
