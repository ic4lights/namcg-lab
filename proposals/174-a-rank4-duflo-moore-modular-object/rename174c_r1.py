# applied once to payload_src_r1.tex (after rename174b_r1.py): group test function Xi -> \mathfrak f (Xi is used in sec:status-A)
p='payload_src_r1.tex'
s=open(p,'rb').read()
n=s.count(rb'\Xi'); assert n==5, n
s=s.replace(rb'\int\Xi(g)', rb'\int\mathfrak f(g)').replace(rb'\Xi', rb'\mathfrak f')
assert s.count(rb'\Xi')==0 and s.count(rb'\mathfrak f')==5
open(p,'wb').write(s); print('ok')
