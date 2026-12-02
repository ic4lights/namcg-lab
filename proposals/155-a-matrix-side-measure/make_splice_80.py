# Integrator one-time splice script: item 155 r1, integrated ordinal 80.
# Abort-before-write: every pin and invariant is asserted on in-memory bytes
# BEFORE any file is modified. Nothing is written until all checks pass.
import hashlib
import os
import shutil
import sys

REPO = r'C:/Users/redgi/Projects/namcg-lab@gpu'
sys.path.insert(0, os.path.join(REPO, 'scripts'))
from payload_kit import to_crlf_payload  # canonical LF->CRLF fold (gatekeeper-pinned)


def sha1(b):
    return hashlib.sha1(b).hexdigest()


PRE_PIN = ('e24431f60c4c7d703be16c04d2d94c33fe1b0afa', 1000541)
PSRC_PIN = ('917b56e9f042e3a35bffd936ab030e3c559f8a91', 2277)
INS_PIN = ('33912450a801e63235f1ee5348d87c975e876439', 2303)
POST_PIN = ('687abc1b2d2fea7151441f2f98599b46958d4f4c', 1002844)
ANCHOR = b'\\paragraph{Missing step.}\r\nAn error-controlled identification'
OFFSET = 58213

LIVE = os.path.join(REPO, 'chapters', 'appH-microscopic-proofs.tex')
PSRC = os.path.join(REPO, 'proposals', '155-a-matrix-side-measure', 'payload_src_r1.tex')
INSF = os.path.join(REPO, 'proposals', '155-a-matrix-side-measure', 'insert-r1.tex')
SPL = os.path.join(REPO, 'proposals', '155-a-matrix-side-measure', 'appH-spliced-r1.tex')
BK = os.path.join(REPO, 'scratch', 'integrator-backup', '080-155-a-matrix-side-measure', 'chapters')

pre = open(LIVE, 'rb').read()
assert not pre.startswith(b'\xef\xbb\xbf'), 'PRE BOM'
assert sha1(pre) == PRE_PIN[0], 'PRE SHA1 PIN FAIL: %s' % sha1(pre)
assert len(pre) == PRE_PIN[1], 'PRE LEN PIN FAIL: %d' % len(pre)
print('PRE-OK  %s %d B' % (sha1(pre), len(pre)))

psrc = open(PSRC, 'rb').read()
assert sha1(psrc) == PSRC_PIN[0], 'PAYLOAD-SRC SHA1 PIN FAIL: %s' % sha1(psrc)
assert len(psrc) == PSRC_PIN[1], 'PAYLOAD-SRC LEN PIN FAIL: %d' % len(psrc)
print('PSRC-OK %s %d B' % (sha1(psrc), len(psrc)))

INS = to_crlf_payload(psrc)
assert not INS.startswith(b'\xef\xbb\xbf'), 'INS BOM'
assert sha1(INS) == INS_PIN[0], 'INS SHA1 PIN FAIL: %s (%d B)' % (sha1(INS), len(INS))
assert len(INS) == INS_PIN[1], 'INS LEN PIN FAIL: %d' % len(INS)
print('INS-OK  %s %d B  newlines=%d' % (sha1(INS), len(INS), INS.count(b'\r\n')))

assert pre.count(ANCHOR) == 1, 'ANCHOR NOT UNIQUE: %d' % pre.count(ANCHOR)
assert pre.find(ANCHOR) == OFFSET, 'ANCHOR OFFSET FAIL: %d' % pre.find(ANCHOR)
assert pre[:OFFSET].count(b'\r\n') + 1 == 376, 'ANCHOR LINE FAIL'
print('ANCHOR-OK unique, byte %d, PRE line 376' % OFFSET)

post = pre[:OFFSET] + INS + pre[OFFSET:]
assert sha1(post) == POST_PIN[0], 'POST SHA1 PIN FAIL: %s' % sha1(post)
assert len(post) == POST_PIN[1], 'POST LEN PIN FAIL: %d' % len(post)
spl = open(SPL, 'rb').read()
assert post == spl, 'POST != appH-spliced-r1.tex'
print('POST-OK %s %d B  == appH-spliced-r1.tex (identity splice verified)' % (sha1(post), len(post)))

cpre = pre.count(b'do not close Problem~A.')
cpost = post.count(b'do not close Problem~A.')
assert (cpre, cpost) == (6, 7), 'CLOSER COUNT FAIL: %d -> %d' % (cpre, cpost)
assert post.count(ANCHOR) == 1, 'POST ANCHOR NOT UNIQUE'
assert post.count(INS) == 1, 'PAYLOAD OCCURRENCE != 1'
lpre = pre.split(b'\r\n')
lpost = post.split(b'\r\n')
assert lpre[15:20] == lpost[15:20], 'LEDGER L16-20 DRIFT'
assert len(lpost) == len(lpre) + INS.count(b'\r\n'), 'LINE COUNT ARITHMETIC FAIL'
print('INVARIANTS-OK closer %d->%d, anchor 1, payload 1, ledger L16-20 identical, +%d lines'
      % (cpre, cpost, INS.count(b'\r\n')))

# --- all checks passed: backup, then write ---
os.makedirs(BK, exist_ok=True)
shutil.copy2(LIVE, os.path.join(BK, 'appH-microscopic-proofs.tex'))
open(INSF, 'wb').write(INS)
open(LIVE, 'wb').write(post)
live2 = open(LIVE, 'rb').read()
assert live2 == post, 'WRITE-BACK MISMATCH'
assert sha1(live2) == POST_PIN[0]
print('WROTE-OK live == POST pin after write')
print('INSERT-R1 written: %s %d B' % (sha1(open(INSF, 'rb').read()), os.path.getsize(INSF)))
print('DONE')
