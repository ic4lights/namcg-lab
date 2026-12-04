# pins164_r1.py -- item 164 round 1: pinned sha1-10/size table for the landing
# contract (live PRE, payload source, insert artifact, spliced POST), a
# re-derivation of the landing contract, and the folder inventory. Run from the
# repository root:
#   python -I proposals/164-a-rank4-noncentral-left-action-locus/pins164_r1.py
# Expected: PINS PASS, exit 0.
import hashlib
import os
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

BS = chr(92).encode()
CR = pk.CRLF
FOL = 'proposals/164-a-rank4-noncentral-left-action-locus/'
ANCHOR = b'\\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated'
CLOSER = b'close nothing in Problem~A.'
EXPECT = [
    ('chapters/appH-microscopic-proofs.tex', '610b8f2531', 1028906),   # PRE (live)
    (FOL + 'payload_src_r1.tex', '32bce510e2', 4427),                  # LF source
    (FOL + 'insert-r1.tex', 'ee78ad23fe', 4433),                       # insert artifact
    (FOL + 'appH-spliced-r1.tex', 'c43583c524', 1033328),              # POST
]
EXPECT_PAYLOAD = ('a98cf00540', 4422)
ANCHOR_OFF, ANCHOR_LINE = 78914, 638
FAILS = 0


def pin(path):
    b = open(path, 'rb').read()
    return hashlib.sha1(b).hexdigest()[:10], len(b)


print('sha1-10         size      path')
for path, sha, size in EXPECT:
    got = pin(path)
    ok = got == (sha, size)
    FAILS += 0 if ok else 1
    print('%s %9d  %s %s' % (sha, size, 'OK ' if ok else 'MISMATCH', path))

src = open(FOL + 'payload_src_r1.tex', 'rb').read()
lines = [ln for ln in src.split(b'\n') if ln and not ln.startswith(b'@@')]
payload = CR.join(lines) + CR + CR
got = (hashlib.sha1(payload).hexdigest()[:10], len(payload))
ok = got == EXPECT_PAYLOAD
FAILS += 0 if ok else 1
print('%s %9d  %s derived payload (from LF source)'
      % (EXPECT_PAYLOAD[0], EXPECT_PAYLOAD[1], 'OK ' if ok else 'MISMATCH'))

pre = open('chapters/appH-microscopic-proofs.tex', 'rb').read()
post = open(FOL + 'appH-spliced-r1.tex', 'rb').read()
off = pre.index(ANCHOR)
contract = [
    ('anchor unique in PRE', pre.count(ANCHOR) == 1),
    ('anchor offset %d' % ANCHOR_OFF, off == ANCHOR_OFF),
    ('anchor line %d' % ANCHOR_LINE, pk.line_of(pre, off) == ANCHOR_LINE),
    ('anchor preceded by blank line', pre[off - 4:off] == CR + CR),
    ('payload inserted exactly once in POST', post.count(payload) == 1),
    ('POST minus payload byte-identical to PRE', post.replace(payload, b'') == pre),
    ('closer token 0 in PRE, 1 in POST', pre.count(CLOSER) == 0 and post.count(CLOSER) == 1),
    ('POST size = PRE + payload', len(post) == len(pre) + len(payload)),
    ('invariants 12/11/11/59 preserved',
     all(post.count(t) == n for t, n in [(b'do not close Problem~A.', 12), (b'Status: OPEN', 11),
                                         (b'CRITICAL PATH', 11), (b'PROGRAMME CONDITIONAL', 59)])),
]
print('landing contract:')
for name, cond in contract:
    FAILS += 0 if cond else 1
    print('  %s %s' % ('OK ' if cond else 'MISMATCH', name))

# control: the contract checks must be able to fail
bad = list(post)
bad[off] = (bad[off] + 1) % 256
bad = bytes(bad)
ctrl = (bad.replace(payload, b'') == pre) or (bad.count(ANCHOR) != 1) or (bad == post)
FAILS += 0 if not ctrl else 1
print('  %s control: byte mutation of POST breaks the contract checks' % ('OK' if not ctrl else 'DEAD'))

print('folder inventory:')
SKIP = {'.', '__pycache__'}
for f in sorted(os.listdir(FOL)):
    if f in SKIP or not os.path.isfile(FOL + f):
        continue
    sha, size = pin(FOL + f)
    kind = ('one-shot patch helper (effect recorded in gen/verify/pins output)'
            if (f.startswith('_fix') or f.startswith('_find')) else 'deliverable')
    print('  %s %8d  %-34s %s' % (sha, size, f, kind))
print('PINS PASS' if FAILS == 0 else 'PINS FAIL (%d)' % FAILS)
sys.exit(0 if FAILS == 0 else 1)
