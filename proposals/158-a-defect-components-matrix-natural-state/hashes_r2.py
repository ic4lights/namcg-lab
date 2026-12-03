#!/usr/bin/env python3
"""Item 158 r2 read-only: sha1/size of every proposal-folder artifact + live appH."""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
names = sorted(n for n in os.listdir(HERE)
               if os.path.isfile(os.path.join(HERE, n)) and not n.startswith('.'))
for n in names:
    d = open(os.path.join(HERE, n), 'rb').read()
    print('%-40s %s %7d' % (n, hashlib.sha1(d).hexdigest(), len(d)))
d = open(os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex'), 'rb').read()
print('%-40s %s %7d' % ('LIVE chapters/appH-microscopic-proofs.tex',
                        hashlib.sha1(d).hexdigest(), len(d)))
