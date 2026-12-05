# pins166_r2.py -- item 166 r2 artifact pins (PRE re-pinned against the LIVE tree).
# Run from repo root: python -I proposals/166-a-rank4-local-weyl-products/pins166_r2.py
import hashlib, os, sys
FOLD = 'proposals/166-a-rank4-local-weyl-products'
PINS = [
    ('chapters/appH-microscopic-proofs.tex',
     '3a3f17734688035883fa2125921c15015cde1bbb', 1036996),
    (FOLD + '/payload_src_r2.tex',
     '1d4208368ca3b3e985f14de83b3e2efcff8f1f40', 2160),
    (FOLD + '/insert-r2.tex',
     '1d4208368ca3b3e985f14de83b3e2efcff8f1f40', 2160),
    (FOLD + '/appH-spliced-r2.tex',
     'db4ea3286cc37f0630ecaad74741e53521058c73', 1039156),
    (FOLD + '/verify166_products_r2.py',
     '04207919dfae27deed218a4301cf423669e463bc', 19658),
    (FOLD + '/make_payload_r2.py',
     '6d3bd92739306aa7e50ea9671e87fa82a945dd83', 7597),
    # superseded r1 artifacts kept for audit (must still match their r1 pins):
    (FOLD + '/payload_src_r1.tex',
     '7292bbd4790dee41b01d1352a66d94a5fe150a51', 1972),
    (FOLD + '/verify166_products.py',
     'd0fdabf19ce3d53d072c1e6e39be27e7279dc80c', 18092),
]
ok = True
for path, sha, ln in PINS:
    b = open(path, 'rb').read()
    good = hashlib.sha1(b).hexdigest() == sha and len(b) == ln
    ok &= good
    print(('  ok   ' if good else '  FAIL ') + path)
last = open(FOLD + '/verify166_products_r2.out', 'rb').read().decode().strip().splitlines()[-1]
g2 = last == 'MOY166 PASS=53 FAIL=0 TEETH_FIRED=5'
ok &= g2; print(('  ok   ' if g2 else '  FAIL ') + 'verify r2 final line: ' + last)
g3 = PINS[3][2] == PINS[0][2] + PINS[1][2]
ok &= g3; print(('  ok   ' if g3 else '  FAIL ') + 'spliced = live + payload (bytes)')
print('PINS ' + ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)
