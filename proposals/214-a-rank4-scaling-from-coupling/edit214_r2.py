# -*- coding: utf-8 -*-
"""Byte-level r1 -> r2 payload edit for proposal 214 (review-r1 findings 1-4).

TeX backslashes are written as the placeholder '@' and converted with bytes([92]); no shell escapes.
Asserts: r1 pinned; each old clause occurs exactly once; '@' absent from r1; 0 control bytes (other than LF)
before/after; per-command backslash counts change only by the edited clauses; r1 wordings gone.
Writes payload_src_r2.tex and payload_r1_r2.diff.
"""
import collections, difflib, hashlib, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
BS = bytes([92])
R1_SHA1, R1_LEN = '07a2eef9b87d68e8a01130a693f7cf0343c1f481', 8012


def tex(s):
    b = s.encode('ascii')
    assert BS not in b
    return b.replace(b'@', BS)


EDITS = [
    ('F1',
     'of no family uniform in the coupling whose members are gauge covariant on an open interval.',
     'of no family uniform in the coupling whose members are gauge covariant, with one unitary or antiunitary @(U@), on an open interval.'),
    ('F2',
     'So uniformity in the coupling together with that independence is the scaling property, while uniformity alone is strictly weaker:',
     'That independence alone is no condition, as @(S_g=g^{-2}S_1@) and gauge covariance on the configurations do not involve the coupling, so a gauge-covariant map preserving @(@Delta S@) at one coupling is one at every coupling; uniformity in the coupling together with that independence is the scaling property, while uniformity alone is strictly weaker:'),
    ('F3',
     'for @(s@neq0@) and @(@mathsf m_3(u)@neq0@) it is not affine modulo constant shifts',
     'for @(s@neq0@), as @(@mathsf m_3(u)@neq0@) for some @(u@), it is not affine modulo constant shifts'),
    ('F4',
     '@(@mathsf n(0)=c_*@) is a constant shift.',
     '@(@mathsf n(0)=c_*@) is a constant shift, and @(T(X)=X+c_*@).'),
]


def cmds(b):
    return collections.Counter(re.findall(re.escape(BS) + rb'([A-Za-z]+|.)', b))


def ctrl(b):
    return sum(1 for x in b if (x < 32 and x != 10) or x == 127)


r1 = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(r1).hexdigest() == R1_SHA1 and len(r1) == R1_LEN, 'r1 pin'
assert b'@' not in r1
assert ctrl(r1) == 0
print('R1   sha1 %s  %d B  backslashes %d  control bytes %d' % (R1_SHA1, len(r1), r1.count(BS), ctrl(r1)))

r2 = r1
expected = cmds(r1)
for tag, old, new in EDITS:
    o, n = tex(old), tex(new)
    assert r2.count(o) == 1, '%s old clause count %d' % (tag, r2.count(o))
    assert r2.count(n) == 0
    r2 = r2.replace(o, n, 1)
    expected = expected - cmds(o) + cmds(n)
    print('EDIT %s  -%d +%d B, backslashes %d -> %d' % (tag, len(o), len(n), o.count(BS), n.count(BS)))
got = cmds(r2)
assert +got == +expected, 'per-command backslash counts differ from the edited clauses'
delta = {k.decode(): got[k] - cmds(r1)[k] for k in set(got) | set(cmds(r1)) if got[k] != cmds(r1)[k]}
print('per-command backslash delta r1->r2 (all from the edited clauses):', dict(sorted(delta.items())))
assert ctrl(r2) == 0 and b'\r' not in r2 and all(x < 128 for x in r2)
assert BS + BS not in r2 and b'@' not in r2
for tag, old, new in EDITS:
    assert r2.count(tex(old)) == 0, '%s old wording survives' % tag
assert r2.count(b'So uniformity in the coupling together') == 0
assert r2.count(b'gauge covariant on an open interval') == 0
assert r2.count(b') and ' + BS + b'(' + BS + b'mathsf m_3') == 0
assert r2.count(b'is a constant shift.') == 0
print('GUARD r1 wordings gone (4); control bytes 0; doubled backslashes 0; ASCII; LF only')
# positive control: the r1-wording guard fires on r1
assert r1.count(b'So uniformity in the coupling together') == 1 and r1.count(b'is a constant shift.') == 1
print('CTRL  r1-wording guard fires on the r1 source')
print('R2   sha1 %s  %d B  backslashes %d (r1 %d, +%d)  lines %d' % (
    hashlib.sha1(r2).hexdigest(), len(r2), r2.count(BS), r1.count(BS), r2.count(BS) - r1.count(BS), r2.count(b'\n')))
with open(os.path.join(HERE, 'payload_src_r2.tex'), 'wb') as fh:
    fh.write(r2)
d = difflib.unified_diff(r1.decode('ascii').splitlines(True), r2.decode('ascii').splitlines(True),
                         'payload_src_r1.tex', 'payload_src_r2.tex', n=0)
with open(os.path.join(HERE, 'payload_r1_r2.diff'), 'w', encoding='ascii', newline='\n') as fh:
    fh.writelines(d)
print('wrote payload_src_r2.tex, payload_r1_r2.diff')
