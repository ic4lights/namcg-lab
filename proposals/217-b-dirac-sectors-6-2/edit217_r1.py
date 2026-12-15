"""Byte-level wording edits to payload_src_r1.tex (TeX backslash written as '@', converted with bytes([92]))."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
BS = bytes([92])
T = lambda s: s.encode('ascii').replace(b'@', BS)
p = os.path.join(HERE, 'payload_src_r1.tex')
s = open(p, 'rb').read()
EDITS = [
    (T('replica built on the doubled data of @(@rho_D@).'),
     T('replica built on the doubled data of @(@rho_D@) defined with @(P_@ast@).')),
    (T('The identity fails for the monodromy @(@mathrm i@), for a background that breaks @(R_@pi@), and with @(P@) in place of @(P_@ast@).'),
     T('The identity fails for the monodromy @(@mathrm i@) and for a background that breaks @(R_@pi@), and with @(P@) in place of @(P_@ast@) the doubled data differ from the background.')),
]
for old, new in EDITS:
    if s.count(new) == 1 and s.count(old) == 0:
        print('already applied:', new[:50])
        continue
    assert s.count(old) == 1, old
    s = s.replace(old, new)
open(p, 'wb').write(s)
assert b'\r' not in s and max(s) < 128
print('SRC bytes', len(s), 'backslashes', s.count(BS))
