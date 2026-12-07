p = 'proposals/182-a-rank4-fluct-onepart-intertwiner/payload_src_r1.tex'
s = open(p, 'rb').read()
R = [
    (rb'and \(\mathcal O\) maps the closed real span of \((\mathcal L_{\mathrm c}\oplus\pi(0,-1)\mathcal L_{\mathrm c})\otimes\mathfrak K_{\mathbb R}\), which is cyclic, into it.',
     rb'and \(\mathcal O\) maps the closed real span of the products of \(\mathcal L_{\mathrm c}\oplus\pi(0,-1)\mathcal L_{\mathrm c}\) with \(\mathfrak K_{\mathbb R}\), which is cyclic, into it.'),
    (rb'with \(\mathcal L_{\mathrm P}\cap\mathcal Y(\mathcal H_-\otimes h)=\mathcal Y(\mathcal L\otimes h)\).',
     rb'with \(\mathcal L_{\mathrm P}\cap\mathcal Y(\mathcal H_-\otimes h)\) equal to \(\mathcal Y(\mathcal L\otimes h)\).'),
]
for a, b in R:
    assert s.count(a) == 1, a[:50]
    s = s.replace(a, b)
open(p, 'wb').write(s)
m = 'proposals/182-a-rank4-fluct-onepart-intertwiner/make182.py'
t = open(m, 'rb').read()
a = rb"rb'\(\mathcal L_{\mathrm P}\cap\mathcal Y(\mathcal H_-\otimes h)=\mathcal Y(\mathcal L\otimes h)\)',"
b = rb"rb'\(\mathcal L_{\mathrm P}\cap\mathcal Y(\mathcal H_-\otimes h)\) equal to \(\mathcal Y(\mathcal L\otimes h)\)',"
assert t.count(a) == 1
t = t.replace(a, b)
open(m, 'wb').write(t)
print('ok')
