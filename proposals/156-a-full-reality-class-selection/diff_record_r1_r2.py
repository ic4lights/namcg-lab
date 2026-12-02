# diff_record_r1_r2.py -- delta guard: r2 payload bytes differ from r1 payload bytes ONLY at the
# authorized review-fix lines (F1-F7), and EVERY authorized line actually changed. Pins all four
# r1 artifacts (item-118 lesson: r1 artifacts must be byte-identical to the pinned versions).
# Run:  python -I diff_record_r1_r2.py
import io, os, sys, hashlib, difflib
FOLDER = os.path.dirname(os.path.abspath(__file__))

def sha1(b): return hashlib.sha1(b).hexdigest()

PINS = {
    'payload_src_r1.tex':  ('e854c34d1be54e9af3d23a94aaffa551ddd9a2ec', 2841),
    'insert-r1.tex':       ('267dfa70aa1e96395d4c866f75b92de2160b7a6b', 2859),
    'appH-spliced-r1.tex': ('0595bd00a5c5c47a1abe4fd8f8d3a525afab8427', 1005703),
    'proposal-r1.md':      ('23784e764edb2ace0c771d94fa5f27777621ff74', 28265),
}
for f, (h, n) in PINS.items():
    b = io.open(os.path.join(FOLDER, f), 'rb').read()
    assert sha1(b) == h and len(b) == n, 'r1 PIN BROKEN %s got %s %d' % (f, sha1(b), len(b))
    print('PIN-OK (r1 unchanged) %s %s %d B' % (f, h, n))

AUTH = {2, 3, 4, 5, 6, 8, 14, 15}   # 1-based line numbers authorized by review F1-F7

def delta_check(a_bytes, b_bytes, auth):
    """Return list of violations: '' means clean."""
    bad = []
    a = a_bytes.splitlines(keepends=True)
    c = b_bytes.splitlines(keepends=True)
    if len(a) != len(c):
        return ['line count changed %d -> %d' % (len(a), len(c))]
    changed = set()
    for i in range(len(a)):
        if a[i] != c[i]:
            changed.add(i + 1)
    extra = sorted(changed - auth)
    missing = sorted(auth - changed)
    if extra:
        bad.append('unauthorized changed lines %r' % extra)
    if missing:
        bad.append('authorized lines not changed %r' % missing)
    # opcode-level proof: only 'replace' ops, no insert/delete of lines
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, c).get_opcodes():
        if tag not in ('equal', 'replace'):
            bad.append('opcode %s at %d..%d (line insertion/deletion)' % (tag, i1, i2))
    return bad

a1 = io.open(os.path.join(FOLDER, 'payload_src_r1.tex'), 'rb').read()
a2 = io.open(os.path.join(FOLDER, 'payload_src_r2.tex'), 'rb').read()
v = delta_check(a1, a2, AUTH)
assert v == [], 'DELTA GUARD: %r' % v
print('DELTA-OK r2 differs from r1 exactly at authorized lines %s' % sorted(AUTH))

FIRED = 0
def ctrl(name, cond):
    global FIRED
    if cond:
        FIRED += 1; print('CTRL-FIRED ' + name)
    else:
        raise SystemExit('CTRL-DEAD ' + name)

L = a2.splitlines(keepends=True)
mut = list(L); mut[15] = mut[15].replace(b'exact', b'EXACT')          # closer line 16
ctrl('delta-fires-on-closer-mutation', delta_check(a1, b''.join(mut), AUTH) != [])
mut = L + [b'extra line.\n']                                           # line insertion
ctrl('delta-fires-on-line-added', delta_check(a1, b''.join(mut), AUTH) != [])
mut = list(L); mut[3] = a1.splitlines(keepends=True)[3]                # revert F1 line 4 to r1
ctrl('delta-fires-on-authorized-revert', delta_check(a1, b''.join(mut), AUTH) != [])
mut = list(L); mut[0] = mut[0].replace(b'locality', b'LOCALITY')       # line 1 (unauthorized)
ctrl('delta-fires-on-line1-mutation', delta_check(a1, b''.join(mut), AUTH) != [])
mut = list(L); mut[16 - 1] = b'closer removed\n'
ctrl('delta-fires-on-closer-removal', delta_check(a1, b''.join(mut), AUTH) != [])
mut = list(L); mut[6] = mut[6].replace(b'pairwise', b'pair  wise')     # line 7 (unauthorized)
ctrl('delta-fires-on-line7-mutation', delta_check(a1, b''.join(mut), AUTH) != [])
print('FIRED = %d / %d' % (FIRED, FIRED))
print('ALL PASS')
