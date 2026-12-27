#!/usr/bin/env python3
"""Package 292 r1 payload generator. Run from the repository root:
    python proposals/292-a-kernel-gauge-about-Yh/make_payload_r1.py
Pins PRE (appH), loads payload_src_r1.tex (LF), converts to CRLF, runs the kit guards with positive controls,
a backslash-survival guard, an escape-prone token-count guard, a label-vocabulary guard and a no-ref guard
(each with its own positive control), splices immediately before Problem A's Missing-step paragraph (directly
after the closer of the item-205 paragraph on the Moyal remainder) and writes the CRLF payload and the spliced
copy into this folder.  Writes nothing outside this folder.
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/292-a-kernel-gauge-about-Yh'
SRC = os.path.join(HERE, 'payload_src_r1.tex')
PRE_PATH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '2c3008d8cf21ceca0baf18270c51a83dc8ae6e14'
PRE_LEN = 1641153
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'An error-controlled identification of the algebraic inclusion generated')
PREV_CLOSER = (b'identify the regions with diamonds without Assumption~\\ref{ass:emergent-op}, '
               b'derive the dictionary assumption, and close nothing in Problem~A.\r\n\r\n')
PREV_HEAD = b'\\paragraph{The Moyal remainder in the replica data of the dressed Darboux-tuple cut'
CLOSER = b'derive the dictionary assumption, and close nothing in Problem~A.\r\n\r\n'


def h(b):
    return hashlib.sha1(b).hexdigest()


src = open(SRC, 'rb').read()
assert b'\r' not in src and src.endswith(b'\n') and not src.endswith(b'\n\n')
print('payload_src_r1.tex sha1 %s  %d B' % (h(src), len(src)))

# ---- PRE pin and anchor ----
pre = pk.read(PRE_PATH, sha1=PRE_SHA1, length=PRE_LEN)
assert pre.count(ANCHOR) == 1
assert pre.count(b'\\paragraph{Missing step.}') > 1          # the bare anchor is not unique
i = pre.index(ANCHOR)
assert pre[i - len(PREV_CLOSER):i] == PREV_CLOSER, 'anchor must directly follow the item-205 closer'
j = pre.rfind(PREV_HEAD, 0, i)
assert j > 0 and pre.find(b'\\paragraph{', j + 1) == i
assert pre.rfind(b'\\label{sec:status-A}', 0, i) > 0 and pre.find(b'\\label{sec:status-B}', 0, i) < 0
print('anchor unique (full form); bare \\paragraph{Missing step.} occurs %d times' % pre.count(b'\\paragraph{Missing step.}'))
print('anchor inside sec:status-A; directly follows the closer of the item-205 paragraph; no paragraph between')

# ---- payload: CRLF, one trailing blank line ----
payload = pk.to_crlf_payload(src)
assert payload.endswith(b'\r\n\r\n') and not payload.endswith(b'\r\n\r\n\r\n')
cfg = pk.GuardConfig(closer=CLOSER, closer_token=b'close nothing in Problem~A', cite_keys=set())
pk.check_payload(payload, cfg)

diff = pk.escape_survival(src, payload)
print('backslash-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
ctrl = payload.replace(b'\\theta', b'\theta', 1)
fired = bool(pk.escape_survival(src, ctrl))
print('CTRL-%s backslash-survival' % ('FIRED' if fired else 'DEAD'))
assert fired
TOKS = (b'\\theta_0', b'\\epsilon', b'\\chi', b'\\mathcal J', b'\\mathcal M', b'\\mathcal L', b'\\partial',
        b'\\alpha', b'\\beta', b'\\delta', b'\\Pi', b'\\lvert', b'\\rvert', b'\\xi', b'\\sqrt', b'\\sin', b'\\frac',
        b'\\bigl', b'\\bigr', b'\\mathsf', b'\\mathrm', b'\\sum', b'\\mu', b'\\neq', b'\\mapsto', b'\\qquad',
        b'\\emph', b'\\paragraph')
for tok in TOKS:
    assert payload.count(tok) == src.count(tok) > 0, tok
print('token counts src == payload > 0 for %d escape-prone tokens' % len(TOKS))
fired = payload.replace(b'\\rvert', b'\rvert', 1).count(b'\\rvert') != src.count(b'\\rvert')
print('CTRL-%s token-count (\\rvert -> CR+vert injected)' % ('FIRED' if fired else 'DEAD'))
assert fired

LABELS = rb'\b(CLOSED|DERIVED|CRITICAL PATH|PROGRAMME CONDITIONAL|OPTIONAL|OPEN)\b'
bad = re.search(LABELS, payload)
print('label-vocabulary: ' + ('CLEAN' if not bad else repr(bad.group(0))))
assert not bad
fired = bool(re.search(LABELS, pk._inject(payload, b' DERIVED ')))
print('CTRL-%s label-vocabulary' % ('FIRED' if fired else 'DEAD'))
assert fired

NOREF = rb'\\(?:ref|eqref|cite|label)\{'
bad = re.search(NOREF, payload)
print('no-ref/cite/label (payload uses only prose references): ' + ('CLEAN' if not bad else repr(bad.group(0))))
assert not bad
fired = bool(re.search(NOREF, pk._inject(payload, b' \\ref{sec:status-B} ')))
print('CTRL-%s no-ref' % ('FIRED' if fired else 'DEAD'))
assert fired

# prose cross-references must name paragraphs that exist before the anchor in sec:status-A
secA = pre[pre.rfind(b'\\label{sec:status-A}', 0, i):i]
PROSE = [b'\\paragraph{The Faddeev--Popov structure of the Darboux-tuple selection',
         b'\\paragraph{The weights of the Darboux-tuple selection from the action',
         b'\\paragraph{Dependence of the replica data of the Darboux-tuple cut on the weights',
         b'\\paragraph{The Moyal remainder in the replica data of the dressed Darboux-tuple cut']
for ptxt in PROSE:
    assert secA.count(ptxt) == 1, ptxt
print('prose-referenced paragraphs present once each in sec:status-A before the anchor (%d)' % len(PROSE))

# ---- splice ----
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert len(post) == len(pre) + len(payload)
assert pre.replace(ANCHOR, payload + ANCHOR) == post
print('POST slice check: OK; independent replace(anchor, INS+anchor) == POST')
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r1.tex'), 'wb').write(post)
open(os.path.join(HERE, 'payload_r1.crlf.tex'), 'wb').write(payload)
print('PAYLOAD sha1 %s  %d B' % (h(payload), len(payload)))
print('POST sha1 %s  %d B' % (h(post), len(post)))
print('wrote spliced copy and CRLF payload')
