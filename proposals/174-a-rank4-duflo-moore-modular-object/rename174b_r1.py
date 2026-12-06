# applied once to payload_src_r1.tex (after rename174_r1.py); not idempotent
p='payload_src_r1.tex'
s=open(p,'rb').read()
a=rb"forces \(\varrho=c\,h_{\mathrm P}\) with \(c>0\), which is not trace class."
b=rb"forces \(\varrho\) to be a positive multiple of \(h_{\mathrm P}\), which is not trace class."
assert s.count(a)==1; s=s.replace(a,b); open(p,'wb').write(s); print('ok')
