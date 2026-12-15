"""Round-2 byte-level edits: payload_src_r1.tex -> payload_src_r2.tex (r1 file untouched).

TeX backslash written as '@' and converted with bytes([92]); no backslash literal appears in this file.
Edits: M1 (gatekeeper corrected snippet, verbatim), M1-consistency (H1 sentence names rho_D defined with P_*),
m1 (replicas, not gluings), m2 (four-dimensional Clifford algebra qualifier). Each old string exactly once.
Run: python proposals/217-b-dirac-sectors-6-2/edit217_r2.py
"""
import hashlib, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
BS = bytes([92])
T = lambda s: s.encode('ascii').replace(b'@', BS)
src_r1 = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(src_r1).hexdigest() == '0564cee3e05dfee40573a2fb703f570b29be1885' and len(src_r1) == 6798
assert b'@' not in src_r1

M1_SNIPPET = T('Which of @(P@) and @(P_@ast@) gives the conjugate of the state prepared by @(H_-@) is not derived here; '
               'defining @(@rho_D@) with @(P_@ast@) assumes that this conjugation is a symmetry of the background. '
               'In the bosonic sectors both are symmetries of the background, and along directions invariant under the '
               'rotations about @(@Sigma@) the two definitions give the same first-order replica data.')
EDITS = [
    ('M1', b'and it also preserves the bosonic coefficient fields.\n\n' + T('@emph{Spinor lifts.}'),
     b'and it also preserves the bosonic coefficient fields. ' + M1_SNIPPET + b'\n\n' + T('@emph{Spinor lifts.}')),
    ('M1-consistency', T('With @(P_@ast@), the first of the two hypotheses'),
     T('With @(@rho_D@) defined with @(P_@ast@), the first of the two hypotheses')),
    ('m1', b'applies to the Dirac part with each of the three recorded gluings,',
     b'applies to the Dirac part in each of the three recorded replicas,'),
    ('m2', T('A Dirac mass, or a Yukawa-type term @(@gamma_5@phi@), would make the data depend on the lift.'),
     T('In the four-dimensional Clifford algebra a Dirac mass, or a Yukawa-type term @(@gamma_5@phi@), would make the data depend on the lift.')),
]
s = src_r1
for tag, old, new in EDITS:
    assert s.count(old) == 1, (tag, 'old count', s.count(old))
    assert s.count(new) == 0, (tag, 'new already present')
    s = s.replace(old, new, 1)
    assert s.count(new) == 1 and s.count(old) == 0
    print('EDIT %-15s applied exactly once (+%d B)' % (tag, len(new) - len(old)))

def cmd_counts(b):
    return {m: len(re.findall(re.escape(BS + m.encode()) + rb'(?![A-Za-z])', b)) for m in ('ast', 'rho', 'Sigma', 'gamma', 'emph', 'ref')}
before, after = cmd_counts(src_r1), cmd_counts(s)
print('per-command backslash counts before', before)
print('per-command backslash counts after ', after)
assert after['ast'] == before['ast'] + 2 and after['rho'] == before['rho'] + 2 and after['Sigma'] == before['Sigma'] + 1
assert all(after[k] == before[k] for k in ('gamma', 'emph', 'ref'))
assert src_r1.count(BS) == 328 and s.count(BS) == 328 + 16 + 3, s.count(BS)
assert bytes([13]) not in s and max(s) < 128 and all(c >= 32 or c == 10 for c in s), 'control byte'
assert not s.startswith(bytes([0xEF, 0xBB, 0xBF])) and b'@' not in s
out = os.path.join(HERE, 'payload_src_r2.tex')
open(out, 'wb').write(s)
assert open(out, 'rb').read() == s
print('SRC r2 bytes %d backslashes %d sha1 %s; 0 control bytes' % (len(s), s.count(BS), hashlib.sha1(s).hexdigest()))
