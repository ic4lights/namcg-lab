# edit_src2_348_r1.py -- reword the beyond-class opening to drop "pursuit"
# (no corpus precedent; banned by the package guard ban-pursued).
import hashlib

P = 'proposals/348-a-state-clause-resolvent-convergence/payload_src_348_r1.tex'
s = open(P, 'rb').read()
print('before: sha1 %s  %d B' % (hashlib.sha1(s).hexdigest(), len(s)))

old = (b'Beyond the affine subclass the reduction fails structurally, and the failure\n'
       b'is recorded here without pursuit. For a quadratic dressing the defect')
new = (b'Beyond the affine subclass the reduction fails structurally.\n'
       b'For a quadratic dressing the defect')
assert s.count(old) == 1, 'anchor count %d' % s.count(old)
s = s.replace(old, new, 1)

assert b'pursu' not in s.lower(), 'pursu* still present'
assert b'packet' not in s, 'packet still present'
assert b'correction term' not in s
assert b'fails structurally' in s, 'req-beyond anchor lost'
open(P, 'wb').write(s)
print('after:  sha1 %s  %d B  LF %d  CR %d' % (hashlib.sha1(s).hexdigest(), len(s), s.count(b'\n'), s.count(b'\r')))
print('ends single LF:', s.endswith(b'\n') and not s.endswith(b'\n\n'))
print('EDIT2 OK')