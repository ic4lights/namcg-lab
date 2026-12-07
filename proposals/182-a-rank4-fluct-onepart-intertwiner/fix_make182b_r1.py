p = 'proposals/182-a-rank4-fluct-onepart-intertwiner/make182.py'
b = open(p, 'rb').read()
b = b.replace(b'\x08igl', rb'\bigl').replace(b'\x08igr', rb'\bigr').replace(b'\x0crac', rb'\frac')
open(p, 'wb').write(b)
L = b.split(b'\n')
print(L[111][:90])
print('control bytes left:', any(c < 32 and c not in (9, 10, 13) for c in b))
