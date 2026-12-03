# verify_163_r1.py -- independent verification for proposal 163 round 1.
# Re-splices the payload from the LF source, checks pins, anchor, byte
# identity, hygiene and reference resolution, with counterexample teeth and
# injected positive controls. Run from the repository root:
#   python -I proposals/163-b-edge-log-order-coefficient/verify_163_r1.py
# Expected: VERIFY PASS, exit 0.
import hashlib
import re
import sys

CR = b'\r\n'
FOL = 'proposals/163-b-edge-log-order-coefficient/'
PRE_SHA = 'f41cc84b2bb41ebe5c2c2197f125f63cc0f31fb4'
PRE_LEN = 1025680
POST_SHA = '610b8f2531e33742ccd661f98bb4c741e0fc44a5'
POST_LEN = 1028906
BLOCK_SHA = 'f2426806423fd78ebe5d752bc5746d8ed02dc61b'
PAYLOAD_SHA = 'f2dcaa93d1383927d38e95aa40b9d4237135a835'
INS_SHA = '83240a9464028c2c30f66d125eb829d43f72a9d7'
ANCHOR = b'\\paragraph{Nearest published statements'
OFFSET = 266925
LINE = 1200
CLOSER = b'close nothing in Problem~B.'
STATUS_RX = rb'(?i)\b(?:open|critical|programme conditional|derived|complete|closed)\b'
CLOSURE_RX = rb'(?i)closes Problem'
SOLVED_RX = rb'(?i)\bresolves Problem'

PASS = FAIL = FIRED = DEAD = 0


def ck(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print('PASS %s' % name)
    else:
        FAIL += 1
        print('FAIL %s' % name)


def ctl(name, probe):
    global FIRED, DEAD
    if probe():
        FIRED += 1
        print('FIRED %s' % name)
    else:
        DEAD += 1
        print('DEAD-CONTROL %s' % name)


def sha(b):
    return hashlib.sha1(b).hexdigest()


pre = open('chapters/appH-microscopic-proofs.tex', 'rb').read()
ck('V1.pre-sha', sha(pre) == PRE_SHA and len(pre) == PRE_LEN)

src = open(FOL + 'payload_src_r1.tex', 'rb').read()
ck('V2.src-lf-only', b'\r' not in src and b'\x00' not in src)
ck('V2.src-ascii', all(c < 0x80 for c in src))
lines = [l for l in src.split(b'\n') if l and not l.startswith(b'@@')]
block = CR.join(lines)
payload = block + CR + CR
ck('V3.block-sha', sha(block) == BLOCK_SHA)
ck('V3.payload-sha', sha(payload) == PAYLOAD_SHA)
ck('V3.no-trailing-ws', all(not l.endswith(b' ') and not l.endswith(b'\t') for l in lines))

ck('V4.anchor-count', pre.count(ANCHOR) == 1)
i = pre.index(ANCHOR)
ck('V4.anchor-offset-line', i == OFFSET and pre.count(b'\n', 0, i) + 1 == LINE)
ck('V4.anchor-blank-before', pre[i - 4:i] == CR + CR)

post = pre[:i] + payload + pre[i:]
sp = open(FOL + 'appH-spliced-r1.tex', 'rb').read()
ck('V5.post-pins', sha(post) == POST_SHA and len(post) == POST_LEN)
ck('V5.splice-reproduces-artifact', post == sp)
ins = open(FOL + 'insert-r1.tex', 'rb').read()
ck('V5.insert-artifact', ins == b'@@BLOCK-A@@' + CR + block + CR and sha(ins) == INS_SHA)
ck('V6.length-account', len(post) == len(pre) + len(payload))
ck('V6.byte-identity-outside', post.replace(payload, b'') == pre)
ck('V6.payload-once-in-post', post.count(payload) == 1 and pre.count(payload) == 0)
ck('V6.anchor-untouched', post.count(ANCHOR) == 1)

ctl('V7.C.identity-fails-if-payload-bytes-dropped',
    lambda: (post[:100] + post[101:]).replace(payload, b'') != pre)
ctl('V7.C.splice-position-matters', lambda: pre[:i + 1] + payload + pre[i + 1:] != post)
ctl('V7.C.payload-must-end-in-blank-line',
    lambda: pre[:i] + block + pre[i:] != post)
ctl('V7.C.anchor-unique-counterexample',
    lambda: pre.count(ANCHOR) == 1 and (pre + ANCHOR).count(ANCHOR) == 2)

ck('V8.closer-zero-before', pre.count(CLOSER) == 0)
ck('V8.closer-one-after', post.count(CLOSER) == 1)
ctl('V8.C.closer-duplication-detected', lambda: (post + CLOSER).count(CLOSER) == 2)

ck('V9.no-ref-cite-label', all(t not in payload for t in (b'\\ref', b'\\cite', b'\\label', b'\\eqref')))
ck('V9.no-display', b'\\[' not in payload and b'\\]' not in payload)
ck('V9.inline-balance', payload.count(b'\\(') == payload.count(b'\\)'))
ck('V10.status-words-absent', not re.search(STATUS_RX, payload))
ctl('V10.C.status-word-detected',
    lambda: bool(re.search(STATUS_RX, payload + b' PROGRAMME CONDITIONAL ')))
ck('V10.closure-claims-absent', not re.search(CLOSURE_RX, payload) and not re.search(SOLVED_RX, payload))
ctl('V10.C.closure-claim-detected', lambda: bool(re.search(CLOSURE_RX, payload + b' closes Problem B')))
ctl('V10.C.solved-claim-detected', lambda: bool(re.search(SOLVED_RX, payload + b' resolves Problem B')))

bodies = re.findall(rb'\\\((.*?)\\\)', payload, re.S)
ck('V11.all-inline-le-53', all(len(m) <= 53 for m in bodies))
ck('V11.nontrivial-inline-count', len(bodies) > 20)
ctl('V11.C.long-inline-detected',
    lambda: any(len(m) > 53 for m in re.findall(rb'\\\((.*?)\\\)', payload + b' \\(' + b'a+' * 30 + b'\\) ', re.S)))

for tok, nn in ((b'\\LUV', 1), (b'Gauss-law edge sector', 1)):
    ck('V12.token-pin %s' % tok, len(re.findall(re.escape(tok) + rb'(?![A-Za-z])', payload)) == nn)
ctl('V12.C.token-duplication-detected',
    lambda: len(re.findall(re.escape(b'\\LUV') + rb'(?![A-Za-z])', payload + b' \\LUV ')) == 2)

for frag, nn in ((b'locality of the coupling on the replica cover', 1),
                 (b'Gauss-law edge sector', 1),
                 (b'paragraph on the order \\(\\Lambda^2\\)', 8),
                 (b'Content dependence of the logarithmic comparison', 1),
                 (b'\\kappa_X=1-n_D/2', 3)):
    ck('V13.reference-resolves-in-PRE %s' % frag, pre.count(frag) == nn)
ck('V13.payload-cites-only-existing-phrases',
   post.count(b'paragraph on the order \\(\\Lambda^2\\)') == 9)

ck('V14.spliced-crlf-only', not re.search(rb'(?<!\r)\n', sp) and b'\r' in sp and sp.count(b'\n') == sp.count(b'\r'))
na_pre = sum(1 for c in pre if c >= 0x80); na_sp = sum(1 for c in sp if c >= 0x80)
ck('V14.nonascii-count-unchanged', na_pre == 3 and na_sp == 3 and all(c < 0x80 for c in payload))
ck('V15.payload-ends-closer', payload.endswith(b'close nothing in Problem~B.' + CR + CR))

print('verify: PASS=%d FAIL=%d FIRED=%d DEAD=%d' % (PASS, FAIL, FIRED, DEAD))
ok = (FAIL == 0 and DEAD == 0 and FIRED >= 8)
print('VERIFY PASS' if ok else 'VERIFY FAIL')
sys.exit(0 if ok else 1)
