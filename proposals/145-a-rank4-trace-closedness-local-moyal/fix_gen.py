p = 'proposals/145-a-rank4-trace-closedness-local-moyal/mk_payload_145_r1.py'
s = open(p, 'rb').read()
old = b"PIN = {b'rho': 21, b'Theta': 33, b'partial': 13, b'ell': 22, b'zeta': 6, b'Omega': 13, b'kappa': 11, b'varepsilon': 3}"
new = b"PIN = {b'rho': 13, b'Theta': 19, b'partial': 8, b'ell': 15, b'zeta': 7, b'Omega': 15, b'kappa': 14, b'varepsilon': 4}  # = grep -o counts on payload_src_r1.tex"
assert s.count(old) == 1, s.count(old)
open(p, 'wb').write(s.replace(old, new))
print('fixed')
