# make_splice_79.py -- integrator byte-surgery for integrated ordinal 79 (proposal 154, r2-certified payload).
# Abort-before-write discipline: every assertion runs before the single open(..., 'wb') write.
# Per gatekeeper ACCEPT review-r4.md (review-r2.md L32 integrator requirements).
import hashlib, sys, os

ROOT = r'C:\Users\redgi\Projects\namcg-lab@gpu'
APP  = os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex')
PROP = os.path.join(ROOT, 'proposals', '154-a-odd-q-extension-selection')
INS_P  = os.path.join(PROP, 'insert-r2.tex')
POST_P = os.path.join(PROP, 'appH-spliced-r2.tex')

PRE_SHA  = '37d26e1cc9ed9d98843416183675c86d4b362874'; PRE_SIZE  = 995450
INS_SHA  = '897f9345251ce4335d21a71d0df55fa60aed32ab'; INS_SIZE  = 5091
POST_SHA = 'e24431f60c4c7d703be16c04d2d94c33fe1b0afa'; POST_SIZE = 1000541
OFF = 53122
ANCHOR = b'\\paragraph{Missing step.}\r\nAn error-controlled identification'
CLOSER = b'they do not close Problem~A'

def sha1(b): return hashlib.sha1(b).hexdigest()

# ---- read inputs -------------------------------------------------------
pre  = open(APP,  'rb').read()
ins  = open(INS_P,  'rb').read()
want = open(POST_P, 'rb').read()

# ---- pin assertions ----------------------------------------------------
assert sha1(pre) == PRE_SHA and len(pre) == PRE_SIZE,   f'PRE pin mismatch: {sha1(pre)}/{len(pre)}'
assert sha1(ins) == INS_SHA and len(ins) == INS_SIZE,   f'INS pin mismatch: {sha1(ins)}/{len(ins)}'
assert sha1(want) == POST_SHA and len(want) == POST_SIZE, f'expected-POST pin mismatch: {sha1(want)}/{len(want)}'
assert ins.count(b'\r\n') == 15 and ins.count(b'\n') == 15 and ins.count(b'\r') == 15, 'INS CRLF profile'
assert all(b < 128 for b in ins), 'INS not pure ASCII'
assert ins.endswith(b'\r\n'), 'INS must end CRLF'

# ---- anchor assertions -------------------------------------------------
n = pre.count(ANCHOR)
assert n == 1, f'anchor count {n} != 1'
assert pre.find(ANCHOR) == OFF, f'anchor offset {pre.find(ANCHOR)} != {OFF}'
line = pre[:OFF].count(b'\r\n') + 1
assert line == 361, f'anchor line {line} != 361'

# ---- splice ------------------------------------------------------------
post = pre[:OFF] + ins + pre[OFF:]

# ---- POST assertions (all before any write) ----------------------------
assert sha1(post) == POST_SHA,   f'POST sha1 {sha1(post)} != {POST_SHA}'
assert len(post) == POST_SIZE,   f'POST size {len(post)} != {POST_SIZE}'
assert post == want,             'POST not byte-identical to appH-spliced-r2.tex'
assert post[:OFF] == pre[:OFF],  'prefix bytes changed'
assert post[OFF + len(ins):] == pre[OFF:], 'suffix bytes changed'
# status/priority/completion label lines (Problem A ledger, L16-20) untouched
lp = pre.split(b'\r\n');  lq = post.split(b'\r\n')
assert lp[15:20] == lq[15:20] == [lp[15],lp[16],lp[17],lp[18],lp[19]], 'ledger L16-20 changed'
assert b'Status: OPEN' in lp[15] or b'Status: OPEN' in lp[16], 'unexpected: Status: OPEN line moved'
# closer token and line count
cpre, cpost = pre.count(CLOSER), post.count(CLOSER)
assert (cpre, cpost) == (3, 4), f'closer token {cpre}->{cpost}, expected 3->4'
dlines = len(lq) - len(lp)
assert dlines == 15, f'line delta {dlines} != 15'

# ---- single write, only after every assertion passed -------------------
open(APP, 'wb').write(post)

# ---- post-write re-hash -------------------------------------------------
live = open(APP, 'rb').read()
assert sha1(live) == POST_SHA and len(live) == POST_SIZE, 'live file does not equal POST pin after write'

print('PRE  ', sha1(pre),  len(pre))
print('INS  ', sha1(ins),  len(ins), 'CRLF=15 ASCII=True')
print('anchor unique=1 offset=', OFF, 'line=', 361)
print('POST ', sha1(post), len(post), '(== appH-spliced-r2.tex)')
print('closer token PRE->POST:', cpre, '->', cpost)
print('line delta:', dlines)
print('ledger L16-20 identical: True')
print('live-after-write', sha1(live), len(live))
print('SPLICE-79 OK')
