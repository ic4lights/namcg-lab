import re
H = 'proposals/146-b-h4-psi-dtn/'
p = open(H + 'payload_src_r1.tex', 'rb').read()
for t in [b'Sigma', b'emph', b'rho', b'varpi', b'delta', b'varepsilon', b'theta', b'ref']:
    print(t, len(re.findall(re.escape(b'\\' + t) + rb'(?![A-Za-z])', p)))
s = open(H + 'make_payload_r1.py', encoding='utf-8').read()
s = s.replace("b'Sigma': 6", "b'Sigma': 4").replace("b'emph': 3", "b'emph': 2")
s = s.replace("b'frac', b'theta'):", "b'frac', b'theta', b'paragraph'):")
open(H + 'make_payload_r1.py', 'w', encoding='utf-8', newline='\n').write(s)
