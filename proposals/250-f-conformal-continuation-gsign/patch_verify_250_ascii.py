r"""
Item 250 - second byte-exact patch: make verify_250.py pure ASCII.

Defect found on the first run (2026-12-21): the L3 check name carries the
Greek letters U+03A9 (Omega) and U+03B7 (eta) inside a printed string.  Under
`python -I` the interpreter ignores PYTHONIOENCODING, so on a cp1252 console
the print raises UnicodeEncodeError and the run aborts at line 208 with
EXIT=1.  The fix keeps the mathematics identical and writes the same statement
in ASCII.

Run:  python -I patch_verify_250_ascii.py   (from this folder)
"""
import hashlib
import sys

PATH = 'verify_250.py'
src = open(PATH, 'rb').read()
before = hashlib.sha1(src).hexdigest()
text = src.decode('utf-8')

OLD = 'L3 det(Ω²η_L) == -Ω^8, so sqrt|g_L| == Omega^4 (Omega>0)'
NEW = 'L3 det(Om^2 eta_L) == -Om^8, so sqrt|g_L| == Omega^4 (Omega>0)'

n = text.count(OLD)
if n != 1:
    print('PATCH ABORT: anchor occurs %d times (expected 1)' % n)
    sys.exit(2)
text = text.replace(OLD, NEW, 1)

# guard positive control: no non-ASCII may survive
left = [(i + 1, ln) for i, ln in enumerate(text.split('\n'))
        if any(ord(c) > 127 for c in ln)]
if left:
    print('PATCH ABORT: non-ASCII remains on lines %s' % [ln for ln, _ in left])
    sys.exit(3)

out = text.encode('utf-8')
open(PATH, 'wb').write(out)
print('PATCH OK: pure ASCII; %s (%d B) -> %s (%d B)'
      % (before, len(src), hashlib.sha1(out).hexdigest(), len(out)))