# pins166_r1.py -- item 166 r1 artifact pins. Run from repo root: python -I proposals/166-a-rank4-local-weyl-products/pins166_r1.py
import hashlib, os, sys
FOLD = 'proposals/166-a-rank4-local-weyl-products'
PINS = [
    ('chapters/appH-microscopic-proofs.tex',
     '3a3f17734688035883fa2125921c15015cde1bbb', 1036996),
    (FOLD + '/payload_src_r1.tex',
     '7292bbd4790dee41b01d1352a66d94a5fe150a51', 1972),
    (FOLD + '/insert-r1.tex',
     '7292bbd4790dee41b01d1352a66d94a5fe150a51', 1972),
    (FOLD + '/appH-spliced-r1.tex',
     '1fb61e038e145e866f4f92669bb55b588f3539cb', 1038968),
    (FOLD + '/verify166_products.py',
     'd0fdabf19ce3d53d072c1e6e39be27e7279dc80c', 18092),
    (FOLD + '/make_payload_r1.py',
     '16ba3ab462b6ee668ce46a28edce9f957f197981', 4522),
]
ok = True
for path, sha, ln in PINS:
    b = open(path, 'rb').read()
    good = hashlib.sha1(b).hexdigest() == sha and len(b) == ln
    ok &= good
    print(('  ok   ' if good else '  FAIL ') + path)
last = open(FOLD + '/verify166_products.out', 'rb').read().decode().strip().splitlines()[-1]
g2 = last == 'MOY166 PASS=52 FAIL=0 TEETH_FIRED=4'
ok &= g2; print(('  ok   ' if g2 else '  FAIL ') + 'verify final line: ' + last)
g3 = PINS[3][2] == PINS[0][2] + PINS[1][2]
ok &= g3; print(('  ok   ' if g3 else '  FAIL ') + 'spliced = live + payload (bytes)')
print('PINS ' + ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)
