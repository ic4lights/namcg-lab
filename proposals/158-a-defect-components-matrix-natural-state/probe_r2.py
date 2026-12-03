#!/usr/bin/env python3
"""Item 158 r2 read-only probe: payload_src_r1.tex byte statistics (no writes)."""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
d = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
print('payload_src_r1 sha1 %s size %d' % (hashlib.sha1(d).hexdigest(), len(d)))
print('total backslash %d' % d.count(b'\\'))
print('psi-token %d' % d.count(b'\\psi'))
print('mathrm-token %d' % d.count(b'\\mathrm'))
print('OLD word Chart-regular states count %d' % d.count(b'Chart-regular states'))
print('NEW word Chart-Schwartz states count %d' % d.count(b'Chart-Schwartz states'))
print('LF count %d; CR present %s' % (d.count(b'\n'), b'\r' in d))
d2 = d.replace(b'Chart-regular states', b'Chart-Schwartz states', 1)
print('swapped size %d; swapped backslash %d; psi %d; mathrm %d'
      % (len(d2), d2.count(b'\\'), d2.count(b'\\psi'), d2.count(b'\\mathrm')))
print('swap delta %d' % (len(d2) - len(d)))

# proposal-r1.md OLD-range statistics for the record fixer
p = open(os.path.join(HERE, 'proposal-r1.md'), 'rb').read()
t = p.decode('utf-8').replace('\r\n', '\n')
sa = 'Scope note (why the statement is restricted to extension domains):'
va = 'Verified numerically: profile ODE'
i, k = t.find(sa), t.find(va)
print('scope-note i %d k %d unique-start %d unique-verified %d joiner-space %r'
      % (i, k, t.count(sa), t.count(va), t[k - 1:k]))
print('OLD_A LF len %d; tail %r' % (k - i, t[k - 60:k]))
sc = '- Subject of D1 restricted to'
vc = '- Vocabulary taken from the record:'
i2, k2 = t.find(sc), t.find(vc)
print('bullet i %d k %d unique %d/%d' % (i2, k2, t.count(sc), t.count(vc)))
print('OLD_C LF len %d; tail %r' % (k2 - i2, t[k2 - 40:k2]))
ob = '| Dom(S*) tails can fail'
print('OLD_B prefix count %d; full line %r' % (t.count(ob), t[t.find(ob):t.find(ob) + 90]))
od = '(numeric check on full grid)'
print('OLD_D count %d' % t.count(od))
for s in ('is the same profile', 'stated and kept', 'restricted (true) statement'):
    print('marker %r count %d' % (s, t.count(s)))
print('total backslash proposal %d' % p.count(b'\\'))
print('backslashes in OLD_A %d OLD_C %d OLD_B-line %d'
      % (t[i:k].count('\\'), t[i2:k2].count('\\'),
         t[t.find(ob):t.find(ob, i) + 200].count('\\')))
