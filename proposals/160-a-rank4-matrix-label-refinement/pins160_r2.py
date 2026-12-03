# pins160_r2.py -- print sha1/size of every file in the proposal folder except
# proposal-r2.md, then the folder digest over sorted name:sha1 lines.
# Run: python -I pins160_r2.py. Prints LF-only lines.
import hashlib, os
FOL = os.path.dirname(os.path.abspath(__file__))
rows = []
for name in sorted(os.listdir(FOL)):
    p = os.path.join(FOL, name)
    if not os.path.isfile(p) or name == 'proposal-r2.md':
        continue
    b = open(p, 'rb').read()
    rows.append((name, hashlib.sha1(b).hexdigest(), len(b)))
for name, h, L in rows:
    print('%s  %s  %d' % (h, name, L))
agg = hashlib.sha1()
for name, h, L in rows:
    agg.update(('%s:%s\n' % (name, h)).encode())
print('FOLDER-DIGEST %s files=%d' % (agg.hexdigest(), len(rows)))
