# pins163_r2.py -- r2 file inventory (supersedes pins163_r1.py's listing; the
# r1 script and its output stay on disk untouched). Hashes every package file
# except the proposal/markdown records and this script itself. Also re-checks
# the frozen r1 payload bytes, the landing anchor and the splice identity so a
# reviewer can confirm "no payload change" mechanically.
# Run from the repository root:
#   python -I proposals/163-b-edge-log-order-coefficient/pins163_r2.py
import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SKIP = ('proposal-r', 'FOLDER-DIGEST', 'pins163_r2')

EXPECT = {
    'chapters/appH-microscopic-proofs.tex': ('f41cc84b2bb41ebe5c2c2197f125f63cc0f31fb4', 1025680),
    'proposals/163-b-edge-log-order-coefficient/payload_src_r1.tex': ('8feaf38800dce56c53bd71aed2e75d5c58a0c955', 3228),
    'proposals/163-b-edge-log-order-coefficient/insert-r1.tex': ('83240a9464028c2c30f66d125eb829d43f72a9d7', 3237),
    'proposals/163-b-edge-log-order-coefficient/appH-spliced-r1.tex': ('610b8f2531e33742ccd661f98bb4c741e0fc44a5', 1028906),
}


def sha(p):
    d = open(p, 'rb').read()
    return hashlib.sha1(d).hexdigest(), len(d)


bad = 0
print('== EXPECTED frozen pins (r1/gatekeeper records) ==')
for rel, (dig, ln) in sorted(EXPECT.items()):
    d, n = sha(os.path.join(ROOT, rel))
    tag = 'OK' if (d == dig and n == ln) else 'MISMATCH'
    bad += tag != 'OK'
    print('%-8s %s %d %s' % (tag, d[:10], n, rel))

print('== landing contract and splice identity ==')
live = open(os.path.join(ROOT, 'chapters/appH-microscopic-proofs.tex'), 'rb').read()
ins = open(os.path.join(HERE, 'insert-r1.tex'), 'rb').read()
spliced = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
anchor = b'\\paragraph{Nearest published statements'
off = live.find(anchor)
line = live[:off].count(b'\r\n') + 1
block = ins[13:-2]
print('anchor count %d offset %d line %d' % (live.count(anchor), off, line))
print('block %s %d' % (hashlib.sha1(block).hexdigest()[:10], len(block)))
ident = live[:off] + block + b'\r\n\r\n' + live[off:] == spliced
print('splice identity (live+block+CRLFCRLF==spliced): %s' % ident)
bad += (not ident) or live.count(anchor) != 1 or off != 266925 or line != 1200

print('== folder inventory ==')
for name in sorted(os.listdir(HERE)):
    p = os.path.join(HERE, name)
    if not os.path.isfile(p) or any(s in name for s in SKIP):
        continue
    d, n = sha(p)
    print('%s %10d  %s' % (d[:10], n, name))
print('PINS163R2 %s' % ('PASS' if bad == 0 else 'FAIL'))
raise SystemExit(0 if bad == 0 else 1)
