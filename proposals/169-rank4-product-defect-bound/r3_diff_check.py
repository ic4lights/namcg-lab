# r3_diff_check.py -- mechanical verification of proposal-r3.md against proposal-r2.md.
#
# Checks (all mechanical; no mathematics is originated or re-derived this round):
#   1. unified byte/line diff r2 -> r3, printed in full;
#   2. every changed region lies inside an expected window (header block, the
#      three review-r2 snippet sites, the three consistency-sweep sites);
#   3. the corrected sites contain the review-r2 snippet content (notation-
#      translated) and the retracted glosses are gone;
#   4. proposal-r3.md is UTF-8 without BOM, LF only;
#   5. every frozen file's sha1/size/mtime is unchanged vs the pre-round
#      inventory written by this round.
#
# Run: python scripts/run_capped.py --timeout 300 -- python -I proposals/169-rank4-product-defect-bound/r3_diff_check.py

import difflib, hashlib, json, os, sys

BASE = 'proposals/169-rank4-product-defect-bound'
R2 = os.path.join(BASE, 'proposal-r2.md')
R3 = os.path.join(BASE, 'proposal-r3.md')

b2 = open(R2, 'rb').read()
b3 = open(R3, 'rb').read()

# ---- 4. encoding hygiene of the output
assert not b3.startswith(b'\xef\xbb\xbf'), 'r3 has a BOM'
assert b'\r' not in b3, 'r3 has CR bytes'
t2 = b2.decode('utf-8')
t3 = b3.decode('utf-8')
l2 = t2.split('\n')
l3 = t3.split('\n')

# ---- 1. unified diff
diff = list(difflib.unified_diff(l2, l3, fromfile='proposal-r2.md',
                                 tofile='proposal-r3.md', lineterm='', n=2))
print('\n'.join(diff))
print('---- diff lines:', len(diff))

# ---- 2. changed regions inside expected windows (0-based r2 line indices)
ALLOWED = {0, 1, 2,            # title + header insertion
           32,                 # Result item 2, second sentence
           38, 39,             # Result item 4
           181, 182,           # section 3 Weyl-pair bullet
           231,                # claim row C6
           233,                # claim row C8
           399, 400, 401}      # "Remaining open step" transfer sentence
sm = difflib.SequenceMatcher(None, l2, l3, autojunk=False)
bad = []
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        continue
    if tag == 'insert':
        if i1 not in ALLOWED:
            bad.append((tag, i1, i2, j1, j2))
    else:
        idxs = set(range(i1, i2))
        if not idxs <= ALLOWED:
            bad.append((tag, i1, i2, j1, j2))
assert not bad, f'changes outside expected windows: {bad}'
print('WINDOW CHECK PASS: all changed regions inside the header block and the')
print('six corrected sites (3 snippet sites + 3 consistency-sweep sites).')

# ---- 3. snippet content present / retracted glosses absent
SNIPPETS = [
    # finding 1, Result item 4 (notation-translated: `f star g` -> `f * g`)
    ('4. On this class the quantization **operators** agree across the Weyl-pair\n'
     '   family: `Q_{alpha,n}(f) = Q(f)` exactly for every `f` of degree at most 2 in\n'
     '   `(x_0,x_1)` with smooth coefficients in `(x_2,x_3)` (appH L170), and the\n'
     '   whole degree-`<= 2` class qualifies, so the operator product `Q(f)Q(g)` is\n'
     '   Weyl-pair independent. The **symbol** of that product is not shown to be:\n'
     '   `f * g` has degree at most 4 in `x` and lies outside the class where appH\n'
     '   L170 gives the equality, and appH L174 records that the order-`Theta^3` part\n'
     '   is fixed only up to the two-parameter family of equivalences. Whether `C_3`\n'
     '   is invariant under that family is **open**; no ordering selection is made\n'
     '   here.'),
    # finding 1, classification row C8 (verbatim)
    ('| C8 | `C_3` is Weyl-pair-invariant | **open** (the operator product is '
     'Weyl-pair independent by appH L170; the symbol-level `C_3` is not, and appH '
     'L174 records the order-`Theta^3` part as fixed only up to the family) |'),
    # finding 2, Result item 2 second sentence
    ('The per-order vanishing `[X_k, Q(f)] = i Q(Theta_kl d_l f)` of appH\n'
     '   L210-218 holds for every smooth `f` of polynomial growth, so it\n'
     '   **generalises** this statement; the degree-`<= 2` restriction here is the\n'
     '   special case (as section 3 states).'),
]
RETRACTED = [
    '4. On this class `Q_{alpha,n} = Q` exactly (a reading of appH L170), so `C_3`\n'
    '   is **Weyl-pair-invariant**: it is not an ordering artifact.',
    '| C8 | `C_3` is Weyl-pair-invariant on this class | established *reading* of '
    'appH L170 (not re-derived) |',
    'L210-218 is exactly the linear-symbol special case of this identity.',
    'So `C_3` is\n  Weyl-pair-invariant.',
    'Weyl-pair invariance (C8)',
    '(appH L210-218 = linear special case)',
]
for s in SNIPPETS:
    assert s in t3, f'snippet content missing from r3: {s[:60]!r}'
for s in RETRACTED:
    assert s not in t3, f'retracted gloss still in r3: {s[:60]!r}'
    assert s in t2 or s.split('\n')[0] in t2, f'retracted string was not in r2: {s[:60]!r}'
print('SNIPPET CHECK PASS: 3/3 corrected snippets present in r3 (content-exact,')
print('notation-translated); 6/6 retracted-gloss strings absent from r3 and present in r2.')

# positive control with teeth: the snippet checker must FIRE on a near-miss
probe = SNIPPETS[1].replace('**open**', '**OPEN**')
assert probe not in t3, 'positive control failed: case-mutated C8 row found'
print('POSITIVE CONTROL PASS: case-mutated C8 row is rejected by the checker.')

# ---- 5. frozen files unchanged
inv = json.load(open(os.path.join(BASE, '_r3_frozen_before.json')))
changed = []
for f, v in inv.items():
    fp = os.path.join(BASE, f)
    b = open(fp, 'rb').read()
    st = os.stat(fp)
    if hashlib.sha1(b).hexdigest() != v['sha1'] or len(b) != v['size'] or st.st_mtime != v['mtime']:
        changed.append(f)
assert not changed, f'frozen files changed: {changed}'
print(f'FROZEN CHECK PASS: {len(inv)}/{len(inv)} frozen files byte-identical '
      '(sha1+size+mtime).')

print('R3DIFF PASS  r2=%dB r3=%dB  lines %d -> %d' % (len(b2), len(b3), len(l2), len(l3)))