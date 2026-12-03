# build_r2_verify.py -- derive verify_162_r2.py from verify_162_r1.py by exact
# byte substitution (artifact names, POST sha, POST length). Structure 1:1:
# same checks, same counts. Run from repo root:
#   python -I proposals/162-a-problem-n-sigma-translation-consumption/build_r2_verify.py
import os

FOL = os.path.join('proposals', '162-a-problem-n-sigma-translation-consumption') + '/'


def sub(b, old, new, n):
    assert b.count(old) == n, 'count %d != %d for %r' % (b.count(old), n, old[:40])
    return b.replace(old, new)


v1 = open(FOL + 'verify_162_r1.py', 'rb').read()
v2 = sub(v1, b'verify_162_r1.py', b'verify_162_r2.py', 2)
v2 = sub(v2, b'round 1', b'round 2', 1)
v2 = sub(v2, b"'insert-r1.tex'", b"'insert-r2.tex'", 1)
v2 = sub(v2, b"'appH-spliced-r1.tex'", b"'appH-spliced-r2.tex'", 1)
v2 = sub(v2, b'5af193ee61f5f37f666292cab631514449e35604',
         b'f41cc84b2bb41ebe5c2c2197f125f63cc0f31fb4', 1)
v2 = sub(v2, b'1025700', b'1025680', 1)
open(FOL + 'verify_162_r2.py', 'wb').write(v2)
print('VERIFY2 wrote %d B (r1 %d B)' % (len(v2), len(v1)))
