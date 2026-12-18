"""Item 220 r1 pin test: verify the PRE pin of appH, the POST pin of the spliced file, and the
insert-only invariants (anchor exactly once, payload exactly once, byte accounting, CRLF, no BOM).
Run from the repository root:
    python proposals/220-b-pstar-connection-conditions-dtn/test_pins_r1.py
"""
import hashlib, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

BS = bytes([92])
T = lambda s: s.encode('ascii').replace(b'@', BS)
PRE_SHA, PRE_LEN = 'c3c1be54ee170af1ac6170a4666a02143a440f48', 1335270
POST_SHA, POST_LEN = '3f7c099ffbae130675450651a73239d2b54e95ff', 1337535
ANCHOR = T('@paragraph{Order @(@LUV^2@): locality of the coupling on the replica cover and the '
           'Gauss-law edge sector of the connection sector (conditional; not closure).}')
ok = True


def chk(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)


pre = open(os.path.join(ROOT, 'chapters/appH-microscopic-proofs.tex'), 'rb').read()
post = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
payload = pk.to_crlf_payload(open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read())

chk('PRE sha1/length', pk.sha1(pre) == PRE_SHA and len(pre) == PRE_LEN)
chk('POST sha1/length', pk.sha1(post) == POST_SHA and len(post) == POST_LEN)
chk('POST = PRE + payload (byte accounting)', len(post) == len(pre) + len(payload))
chk('anchor exactly once in PRE and POST', pre.count(ANCHOR) == 1 and post.count(ANCHOR) == 1)
chk('payload exactly once in POST, zero in PRE', post.count(payload) == 1 and pre.count(payload) == 0)
chk('no BOM in POST', not post.startswith(bytes([0xEF, 0xBB, 0xBF])))
chk('CRLF count POST = PRE + payload', post.count(b'\r\n') == pre.count(b'\r\n') + payload.count(b'\r\n'))
chk('no bare LF introduced', len(re.findall(rb'(?<!\r)\n', post)) == len(re.findall(rb'(?<!\r)\n', pre)))
# positive control: a corrupted anchor must not be present (teeth for the anchor check)
chk('corrupted-anchor control absent', pre.count(T('@paragraph{Order @(@LUV^2@): locality XX')) == 0)
# the scoped status sentence occurs once more in POST than PRE (the inserted paragraph adds one)
stat = b'Problem~B remains open and PROGRAMME CONDITIONAL.'
chk('status sentence count POST = PRE + 1', post.count(stat) == pre.count(stat) + 1)
print('PINS220 ' + ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)