"""Item 219 r2 pin test: POST -> PRE by inverse replacement; only the eight listed lines differ.
Run from the repository root: python proposals/219-b-p-pairing-tier-correction/test_pins_r2.py
"""
import hashlib, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sh = lambda b: hashlib.sha1(b).hexdigest()
NL = chr(10)
PRE_SHA, PRE_LEN = '6d3f5fcc7065e53bec982651106bb991ba56c1a0', 1334514
POST_SHA, POST_LEN = 'c3c1be54ee170af1ac6170a4666a02143a440f48', 1335270
CRLF = bytes([13, 10])
post = open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'rb').read()
assert sh(post) == POST_SHA and len(post) == POST_LEN, ('POST pin', sh(post), len(post))
live = open(os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex'), 'rb').read()
print('live appH sha1 %s %d B -> %s' % (sh(live), len(live), 'PRE pin' if sh(live) == PRE_SHA else 'NOT PRE (re-anchor needed)'))
src = open(os.path.join(HERE, 'edit219_r2.py'), encoding='ascii').read()
i, j = src.index('EDITS = ['), src.index(NL + 'def cmds')
BS = bytes([92])
ns = {'T': lambda t: t.encode('ascii').replace(b'@', BS)}
exec(src[i:j], ns)
EDITS = ns['EDITS']
assert [e[0] for e in EDITS] == ['E1', 'E2', 'E3', 'E4a', 'E4b', 'E5', 'E6', 'E7']
rec = post
for tag, why, old, new in reversed(EDITS):
    assert rec.count(new) == 1, (tag, 'new count', rec.count(new))
    assert post.count(old) == 0, (tag, 'old wording still present in POST')
    rec = rec.replace(new, old, 1)
    print('INV %s: new span found once, old absent in POST' % tag)
assert sh(rec) == PRE_SHA and len(rec) == PRE_LEN, ('reconstructed PRE', sh(rec), len(rec))
print('reconstructed PRE sha1 %s %d B == PRE pin' % (sh(rec), len(rec)))
a, b = rec.split(CRLF), post.split(CRLF)
assert len(a) == len(b)
diff = [k + 1 for k in range(len(a)) if a[k] != b[k]]
assert diff == [2701, 2708, 2715, 2717, 2721, 2748, 2907, 2922], diff
print('changed lines:', diff, '(no other line differs); lines', post.count(CRLF), 'delta B', len(post) - len(rec))
bad = post[:100] + b'X' + post[101:]
assert sh(bad) != POST_SHA
print('CTRL-FIRED corrupted POST fails the pin')
# E4 split: the transfer sentence must not sit on the definition line 2717, and must sit on line 2721
L = b.__getitem__
assert b'P_' + BS + b'ast' not in L(2716) and b'same first-order replica data' in L(2720)
assert L(2720).index(b'breaks these statements). Since') < L(2720).index(b'Along these directions')
print('E4 split: transfer sentence on line 2721 after "breaks these statements)." and absent from line 2717')
assert b'not examined here; for' in L(2921) and b'not examined; for' not in L(2921)
print('E7: line 2922 reads "not examined here; for"')
for probe in [b'taken here to be', b'paragraph on the conjugate of the half-space state',
              b'paragraph on Dirac fields and the reflection of the slice', b'defined with the reflection',
              b'the comparison for the pairing', b'not examined here']:
    print('probe count in POST %r: %d (PRE %d)' % (probe.decode(), post.count(probe), rec.count(probe)))
print('TEST PINS PASS')
