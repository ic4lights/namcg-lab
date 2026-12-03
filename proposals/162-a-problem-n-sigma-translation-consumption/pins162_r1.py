import hashlib
import os

FOLDER = os.path.dirname(os.path.abspath(__file__))
EXCLUDE = {'pins162_r1.py', 'pins162_r1.out', '__pycache__'}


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
