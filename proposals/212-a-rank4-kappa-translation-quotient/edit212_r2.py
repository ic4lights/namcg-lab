# -*- coding: utf-8 -*-
"""Byte-level edit payload_src_r1.tex -> payload_src_r2.tex (review-212-r1 Corrected snippet (a), (b), (c)).

TeX backslashes are written through the placeholder '@' -> bytes([92]); '@' does not occur in the source.
This script contains no backslash escapes that the TeX bytes depend on: the command scanner and the
control-byte check are byte-code based.
"""
import hashlib
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
BS = bytes([92])
LF = 10


def T(s):
    return s.encode('ascii').replace(b'@', BS)


def commands(b):
    """Multiset of TeX control sequences: backslash + letters, or backslash + one non-letter."""
    out = []
    i = 0
    while i < len(b):
        if b[i] == 92:
            j = i + 1
            while j < len(b) and (65 <= b[j] <= 90 or 97 <= b[j] <= 122):
                j += 1
            if j == i + 1:
                j = i + 2
            out.append(b[i:j])
            i = j
        else:
            i += 1
    return Counter(out)


def control_bytes(b):
    return sum(1 for x in b if (x < 32 and x != LF) or x == 127)


src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(src).hexdigest() == '838957804b9250266e3cb64136704be13ca72e82' and len(src) == 7767
assert b'@' not in src

EDITS = [
    ('a',
     T(", so none of them depends on @(@kappa@), and an identification of the generator of the flow with @(H_D@) of Definition~@ref{def:rhoD}, which would compare operators on the Fock space over @(@mathfrak h_{@mathrm{fl}}@), sees the flow only through its action on the fluctuations, which is the same for every lift."),
     T(", so none of them depends on @(@kappa@); the generator @(@mathsf L_{@mathrm P}@) of the flow, whose identification with @(H_D@) of Definition~@ref{def:rhoD} is not treated here, is the generator of its action on the fluctuations, which is the same for every lift.")),
    ('b',
     T("not a function of the commutators, such as a mass term."),
     T("not a function of the commutators, such as a mass term, where it is defined.")),
    ('c',
     T("The shift itself stays undetermined: no recorded use fixes @(@mu@) or @(M@), and no covariance under conjugations fixes @(@mu@), the trace being invariant under them."),
     T("The shift itself stays undetermined: no recorded use fixes @(@mu@) or @(M@), and, by the preceding paragraph, covariance under @(@mathcal U_0@) and under the @(U_{@alpha,n}@) leaves @(@mu@) free.")),
]

out = src
expected = Counter()
for tag, old, new in EDITS:
    assert out.count(old) == 1, (tag, out.count(old))
    assert control_bytes(new) == 0, tag
    out = out.replace(old, new, 1)
    d = commands(new)
    d.subtract(commands(old))
    dd = {k.decode(): v for k, v in d.items() if v}
    expected.update(commands(new))
    expected.subtract(commands(old))
    print('edit %s: backslashes old %d -> new %d; command delta %s'
          % (tag, old.count(BS), new.count(BS), dd))

cs, co = commands(src), commands(out)
delta = {k.decode(): co[k] - cs[k] for k in set(cs) | set(co) if co[k] != cs[k]}
assert delta == {k.decode(): v for k, v in expected.items() if v}, (delta, expected)
print('total command delta (equals the sum of the clause deltas):', dict(sorted(delta.items())))

# per-command counts outside the edited clauses are unchanged
rest_src, rest_out = src, out
for tag, old, new in EDITS:
    rest_src = rest_src.replace(old, b'')
    rest_out = rest_out.replace(new, b'')
assert rest_src == rest_out, 'bytes outside the edited clauses changed'
print('bytes outside the three edited clauses: identical')

assert control_bytes(out) == 0 and 13 not in out and all(x < 128 for x in out)
assert not out.startswith(bytes([0xEF, 0xBB, 0xBF]))
print('backslashes src %d -> r2 %d' % (src.count(BS), out.count(BS)))
print('control bytes 0; ASCII; LF only; lines %d (r1 %d)' % (out.count(b'\n'), src.count(b'\n')))

# positive controls: the control-byte and command-delta checks fire
assert control_bytes(out + bytes([13])) == 1 and control_bytes(out.replace(BS + b'kappa', bytes([13]) + b'kappa', 1)) == 1
_bad = out.replace(BS + b'kappa', b'kappa', 1)
assert commands(_bad) != co
print('CTRL control-byte check fires on an injected CR; command multiset changes on a removed backslash')

for tag, old, new in EDITS:
    assert out.count(old) == 0 and out.count(new) == 1
print('r1 wordings gone, r2 wordings present once each')
open(os.path.join(HERE, 'payload_src_r2.tex'), 'wb').write(out)
print('SRC r2 sha1 %s  %d B' % (hashlib.sha1(out).hexdigest(), len(out)))
