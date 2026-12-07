import re
p = 'proposals/182-a-rank4-fluct-onepart-intertwiner/payload_src_r1.tex'
s = open(p, 'rb').read()
for m in re.findall(rb'\\\((.*?)\\\)', s, re.S):
    if len(m) > 90:
        print(len(m), m)
R = [
    (rb'They do not compute \(K_0\), identify \(\mathcal L_{\mathrm P}\)',
     rb'They do not compute \(K_0\), do not identify \(\mathcal L_{\mathrm P}\)'),
]
for a, b in R:
    assert s.count(a) == 1
    s = s.replace(a, b)
open(p, 'wb').write(s)
print('ok')
