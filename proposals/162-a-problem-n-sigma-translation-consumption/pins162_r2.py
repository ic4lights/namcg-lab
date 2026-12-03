import hashlib
import os

FOLDER = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(FOLDER, '..', '..'))
EXCLUDE = {'pins162_r2.py', 'pins162_r2.out', '__pycache__'}


def sha1(path):
    h = hashlib.sha1()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(65536), b''):
            h.update(chunk)
    return h.hexdigest()


rows = []
for name in sorted(os.listdir(FOLDER)):
    p = os.path.join(FOLDER, name)
    if not os.path.isfile(p) or name in EXCLUDE:
        continue
    if name.startswith('proposal-r') or name == 'FOLDER-DIGEST.md':
        continue
    rows.append((name, sha1(p), os.path.getsize(p)))

acc = hashlib.sha1()
for name, d, n in rows:
    print(f'{d}  {n:>9}  {name}')
    acc.update((name + ' ' + d + ' ' + str(n) + '\n').encode())
print('FOLDER-DIGEST sha1 ' + acc.hexdigest() + ' over ' + str(len(rows)) + ' files')

live = os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex')
print('PRE(live)   sha1 %s  %d B' % (sha1(live), os.path.getsize(live)))
post = os.path.join(FOLDER, 'appH-spliced-r2.tex')
print('POST(r2exp) sha1 %s  %d B' % (sha1(post), os.path.getsize(post)))
