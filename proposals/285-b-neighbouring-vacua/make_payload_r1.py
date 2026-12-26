#!/usr/bin/env python3
"""Package 285 r1 payload generator. Run from the repository root:
    python proposals/285-b-neighbouring-vacua/make_payload_r1.py
Pins PRE (appH, bib), converts payload_src_r1.tex to CRLF, runs the kit guards with positive controls, a
backslash-survival guard and a single-status-phrase guard (each with its own positive control), splices before
the 'Replica insertion identity' paragraph, appends the bib entry, and writes spliced copies into this folder.
"""
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/285-b-neighbouring-vacua'
PRE_PATH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '0c35d10d88c5e190873abade5bc910a733bcd4ea'
PRE_LEN = 1594128
BIB_PATH = 'bib/namcg.bib'
BIB_SHA1 = '2773ecfe179dcf7de3884ed17a9f6cba53962bec'
BIB_LEN = 45195
ANCHOR = b'\\paragraph{Replica insertion identity (conditional; not closure).}\r\n'
CLOSER = b'derive Assumption~\\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n'

pre = pk.read(PRE_PATH, sha1=PRE_SHA1, length=PRE_LEN)
assert pre.count(ANCHOR) == 1, 'anchor not unique'
bib = pk.read(BIB_PATH, sha1=BIB_SHA1, length=BIB_LEN)

src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
payload = pk.to_crlf_payload(src)
if not payload.endswith(b'\r\n\r\n'):
    payload = payload + b'\r\n'
cfg = pk.GuardConfig(closer=CLOSER, closer_token=b'Problem~B remains open',
                     cite_keys={b'HerzogNishioka2016', b'AriasBlancoCasiniHuerta2017'})
pk.check_payload(payload, cfg)

diff = pk.escape_survival(src, payload)
print('backslash-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
ctrl = payload.replace(b'\\rho', b'\rho', 1)
assert ctrl != payload
fired = bool(pk.escape_survival(src, ctrl))
print('CTRL-%s backslash-survival' % ('FIRED' if fired else 'DEAD'))
assert fired

STATUS = rb'\b(CLOSED|DERIVED|CRITICAL PATH|OPTIONAL|PROGRAMME CONDITIONAL)\b'
hits = re.findall(STATUS, payload)
print('status-vocabulary: %s' % hits)
assert hits == [b'PROGRAMME CONDITIONAL'] and payload.endswith(CLOSER)
ctrl = pk._inject(payload, b' DERIVED ')
fired = re.findall(STATUS, ctrl) != [b'PROGRAMME CONDITIONAL']
print('CTRL-%s status-vocabulary' % ('FIRED' if fired else 'DEAD'))
assert fired

post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert pre[i - 4:i] == b'\r\n\r\n'
print('POST slice check: OK')
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r1.tex'), 'wb').write(post)
open(os.path.join(HERE, 'payload_r1.crlf.tex'), 'wb').write(payload)

entry = pk.to_crlf_payload(open(os.path.join(HERE, 'bib_entry_r1.bib'), 'rb').read())
entry = entry.rstrip(b'\r\n') + b'\r\n'
assert b'AriasBlancoCasiniHuerta2017' not in bib
bpost = pk.append_bib(bib, entry)
print('BIB PRE  sha1 %s %d B' % (pk.sha1(bib), len(bib)))
print('BIB INS  sha1 %s %d B' % (pk.sha1(entry), len(entry)))
print('BIB POST sha1 %s %d B' % (pk.sha1(bpost), len(bpost)))
open(os.path.join(HERE, 'namcg-spliced-r1.bib'), 'wb').write(bpost)
print('wrote spliced copies')
