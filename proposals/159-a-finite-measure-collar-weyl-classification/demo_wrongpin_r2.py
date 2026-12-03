#!/usr/bin/env python3
"""Item 159 r2 wrong-pin demo (mirrors demo_wrongpin_r1.py): a generator whose
PRE_SHA pin is wrong must abort rc=1 with 'ABORT: wrong-pre-pin' and leave the
three artifacts and the whole folder byte-identical (folder digest, __pycache__
excluded). Exit 0 iff the demo passed."""
import hashlib
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
GEN = 'make_payload_r2.py'
MUT = '_mutant_wrongpin_r2.py'
ARTS = ['payload_src_r2.tex', 'insert-r2.tex', 'appH-spliced-r2.tex']
GOOD = "PRE_SHA = '825d838a19ac7c6379bf7686568174e2679ea7fc'"
BAD = "PRE_SHA = '0123456789012345678901234567890123456789'"


def folder_digest():
    h = hashlib.sha1()
    for root, dirs, files in os.walk(HERE):
        dirs[:] = [d for d in dirs if d != '__pycache__']
        for fn in sorted(files):
            if fn == MUT:
                continue
            p = os.path.join(root, fn)
            rel = os.path.relpath(p, HERE).replace(os.sep, '/').encode('latin-1')
            h.update(rel)
            h.update(open(p, 'rb').read())
    return h.hexdigest()


src = open(os.path.join(HERE, GEN), encoding='utf-8', newline='').read()
assert src.count(GOOD) == 1, 'generator PRE pin line not found'
before = {fn: open(os.path.join(HERE, fn), 'rb').read() for fn in ARTS}
files_before = sorted(f for f in os.listdir(HERE)
                      if f not in ('__pycache__', MUT))
fdig = folder_digest()
mpath = os.path.join(HERE, MUT)
try:
    open(mpath, 'wb').write(src.replace(GOOD, BAD, 1).encode('utf-8'))
    r = subprocess.run([sys.executable, '-I', mpath], cwd=HERE,
                       capture_output=True, text=True)
    out = (r.stdout or '') + (r.stderr or '')
finally:
    os.remove(mpath)

after = {fn: open(os.path.join(HERE, fn), 'rb').read() for fn in ARTS}
files_after = sorted(f for f in os.listdir(HERE)
                     if f not in ('__pycache__', MUT))
checks = [
    ('rc==1', r.returncode == 1),
    ('ABORT: wrong-pre-pin printed', 'ABORT: wrong-pre-pin' in out),
    ('no artifact bytes changed', before == after),
    ('no new folder files', files_before == files_after),
    ('folder digest unchanged', folder_digest() == fdig),
    ('mutant deleted', not os.path.exists(mpath)),
]
for name, ok in checks:
    print('CHK %s : %s' % ('PASS' if ok else 'FAIL', name))
allok = all(ok for _n, ok in checks)
print('folder digest %s' % fdig)
print('DEMO-WRONGPIN-R2 %s' % ('PASS' if allok else 'FAIL'))
sys.exit(0 if allok else 1)
