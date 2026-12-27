#!/usr/bin/env python3
"""Package 285 r2 payload generator. Run from the repository root:
    python proposals/285-b-neighbouring-vacua/make_payload_r2.py
Pins PRE (appH, bib) and review-r1.md (sha1). Re-applies the gatekeeper's corrected snippets (a)-(g) of
review-r1.md to payload_src_r1.tex (each old string must occur exactly once, whitespace-flexible; each old/new
string is taken verbatim from the pinned review) and asserts that payload_src_r2.tex equals the result up to line
breaks (and contains each new snippet verbatim up to line breaks). Then: CRLF conversion, kit guards with positive
controls, backslash-survival and single-status-phrase guards (each with its own positive control), splice before
the 'Replica insertion identity' paragraph, bib append (entry unchanged from r1), spliced copies in this folder.
"""
import hashlib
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
REVIEW_SHA1 = 'e849d0a44181f8290c3cfe56ca5f38c728414504'
SRC_R1_SHA1 = 'bee5af7e64cbe78a090d6db11aff0c8de4da5c0e'
ANCHOR = b'\\paragraph{Replica insertion identity (conditional; not closure).}\r\n'
CLOSER = b'derive Assumption~\\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n'

# ---- review pin and snippet extraction
rv_b = open(os.path.join(HERE, 'review-r1.md'), 'rb').read()
assert hashlib.sha1(rv_b).hexdigest() == REVIEW_SHA1, 'review-r1.md changed'
rv = rv_b.decode('utf-8')
sec = rv[rv.index('## Corrected snippet'):]
P = re.findall(r'`([^`]*)`', sec)
assert P[0] == 'payload_src_r1.tex' and len(P) == 27
PAIRS = [('a', 1, 2), ('b1', 3, 4), ('b2', 5, 6), ('c', 7, 8), ('d1', 9, 10), ('d2', 11, 12), ('d3', 13, 14),
         ('e1', 15, 16), ('f', 18, 19), ('g', 20, 21)]
DELETE_E2 = P[17]
assert '\u2026' in DELETE_E2 and DELETE_E2.startswith('What such a term changes is')
# spot pins: each extracted snippet is the one the review labels
assert P[2].endswith('of Equation~\\eqref{eq:first-law}') and '\\(\\xi^\\nu\\)' in P[2]
assert P[4].startswith('the Bisognano--Wichmann theorem identifies')
assert P[6].endswith('while the transverse derivatives integrate to zero, so')
assert P[8] == 'for general regions in spacetime dimension three and higher,'
assert P[10].startswith('Read by the form of the terms,') and 'eq:Smatrix' in P[10]
assert P[12] == 'constant for a regulator tied to the background metric of this comparison'
assert P[14] == 'When the region varies with that background metric,'
assert 'Adler--Zee split of the induced coefficient.' in P[16]
assert 'as for the further area term of the paragraph on the Adler--Zee split;' in P[19]
assert 'those on \\(c\\) and \\(b_2\\)' in P[21]


def flex(s):
    return r'\s+'.join(re.escape(t) for t in s.split())


src1_b = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(src1_b).hexdigest() == SRC_R1_SHA1, 'payload_src_r1.tex changed'
src = src1_b.decode('ascii')
for name, o, n in PAIRS:
    ms = list(re.finditer(flex(P[o]), src))
    assert len(ms) == 1, (name, len(ms))
    src = src[:ms[0].start()] + P[n] + src[ms[0].end():]
    print('snippet %-3s applied (old once, new verbatim from review)' % name)
head, tail = [t.strip() for t in DELETE_E2.split('\u2026')]
ms = list(re.finditer(r'\s*' + flex(head) + r'.*?' + flex(tail), src, re.S))
assert len(ms) == 1
src = src[:ms[0].start()] + src[ms[0].end():]
print('snippet e2  applied (final sentence deleted once)')

src2_b = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
src2 = src2_b.decode('ascii')
assert src2.split() == src.split(), 'payload_src_r2.tex differs from r1 + snippets beyond line breaks'
norm2 = ' '.join(src2.split())
for name, o, n in PAIRS:
    assert ' '.join(P[n].split()) in norm2 and ' '.join(P[o].split()) not in norm2, name
assert 'What such a term changes' not in norm2
print('payload_src_r2.tex == payload_src_r1.tex + snippets (a)-(g), up to line breaks: OK')
# positive control: a one-word drift from the snippet must be caught
ctrl = re.sub(r'background(\s+)metric(\s+)of(\s+)this', r'metric\2of\3this', src2, count=1)
assert ctrl != src2
fired = ctrl.split() != src.split()
print('CTRL-%s snippet-verbatim' % ('FIRED' if fired else 'DEAD'))
assert fired

# ---- PRE pins
pre = pk.read(PRE_PATH, sha1=PRE_SHA1, length=PRE_LEN)
assert pre.count(ANCHOR) == 1, 'anchor not unique'
bib = pk.read(BIB_PATH, sha1=BIB_SHA1, length=BIB_LEN)

payload = pk.to_crlf_payload(src2_b)
if not payload.endswith(b'\r\n\r\n'):
    payload = payload + b'\r\n'
cfg = pk.GuardConfig(closer=CLOSER, closer_token=b'Problem~B remains open',
                     cite_keys={b'HerzogNishioka2016', b'AriasBlancoCasiniHuerta2017'})
pk.check_payload(payload, cfg)

diff = pk.escape_survival(src2_b, payload)
print('backslash-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
ctrl = payload.replace(b'\\rho', b'\rho', 1)
assert ctrl != payload
fired = bool(pk.escape_survival(src2_b, ctrl))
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
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r2.tex'), 'wb').write(post)
open(os.path.join(HERE, 'payload_r2.crlf.tex'), 'wb').write(payload)

entry = pk.to_crlf_payload(open(os.path.join(HERE, 'bib_entry_r1.bib'), 'rb').read())
entry = entry.rstrip(b'\r\n') + b'\r\n'
assert b'AriasBlancoCasiniHuerta2017' not in bib
bpost = pk.append_bib(bib, entry)
print('BIB PRE  sha1 %s %d B' % (pk.sha1(bib), len(bib)))
print('BIB INS  sha1 %s %d B' % (pk.sha1(entry), len(entry)))
print('BIB POST sha1 %s %d B' % (pk.sha1(bpost), len(bpost)))
open(os.path.join(HERE, 'namcg-spliced-r2.bib'), 'wb').write(bpost)
print('wrote spliced copies')
