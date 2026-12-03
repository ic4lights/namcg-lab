# pins163_r1.py -- sha1/size inventory for proposal 163 round 1.
# Run from repo root: python -I proposals/163-b-edge-log-order-coefficient/pins163_r1.py
import hashlib
import os

FOL = 'proposals/163-b-edge-log-order-coefficient/'
EXCLUDE = {'pins163_r1.py', 'pins163_r1.out', '__pycache__'}
rows = []
for name in sorted(os.listdir(FOL)):
    path = FOL + name
    if name in EXCLUDE or not os.path.isfile(path):
        continue
    if name.startswith('proposal-r') or name == 'FOLDER-DIGEST.md':
        continue
    b = open(path, 'rb').read()
    rows.append((hashlib.sha1(b).hexdigest(), len(b), name))
live = open('chapters/appH-microscopic-proofs.tex', 'rb').read()
print('%s  %d  chapters/appH-microscopic-proofs.tex (live PRE pin)' % (hashlib.sha1(live).hexdigest(), len(live)))
for h, s, name in rows:
    print('%s  %d  %s' % (h, s, name))
print('FILES %d' % len(rows))
