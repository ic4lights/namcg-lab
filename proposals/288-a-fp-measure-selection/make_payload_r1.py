#!/usr/bin/env python3
"""Package 288 r1 payload generator. Run from the repository root:
    python proposals/288-a-fp-measure-selection/make_payload_r1.py
Pins PRE, converts payload_src_r1.tex to CRLF, runs the kit guards (with positive controls), a backslash-survival
guard and a label-vocabulary guard (each with its own positive control), splices before Problem A's
Missing-step paragraph (directly after the paragraph of item 200), and writes the spliced copy here.
"""
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/288-a-fp-measure-selection'
PRE_PATH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '8144b31ba4c0dbfc18103e0104f262da6f98c735'
PRE_LEN = 1615154
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'An error-controlled identification of the algebraic inclusion generated')
PREV_CLOSER = b'depend on \\(h\\), and close nothing in Problem~A.\r\n\r\n'
CLOSER = b'depend on \\(h\\), and close nothing in Problem~A.\r\n\r\n'

pre = pk.read(PRE_PATH, sha1=PRE_SHA1, length=PRE_LEN)
assert pre.count(ANCHOR) == 1
i = pre.index(ANCHOR)
assert pre[i - len(PREV_CLOSER):i] == PREV_CLOSER, 'anchor must directly follow the item-200 paragraph closer'
assert pre.rfind(b'\\paragraph{The weights of the Darboux-tuple selection from the action', 0, i) > 0
print('anchor unique; directly follows the closer of the weights-from-the-action paragraph')

src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert b'\r' not in src
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(closer=CLOSER, closer_token=b'close nothing in Problem~A', cite_keys=set())
pk.check_payload(payload, cfg)

diff = pk.escape_survival(src, payload)
print('backslash-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
ctrl = payload.replace(b'\\theta', b'\theta', 1)
fired = bool(pk.escape_survival(src, ctrl))
print('CTRL-%s backslash-survival' % ('FIRED' if fired else 'DEAD'))
assert fired
for tok in (b'\\theta_0', b'\\eta', b'\\xi', b'\\epsilon', b'\\mathsf a', b'\\mathrm{ad}', b'\\Lambda',
            b'\\Delta_K', b'\\ell_A', b'\\alpha', b'\\beta', b'\\nu'):
    assert payload.count(tok) == src.count(tok) > 0, tok
print('token counts src == payload for 12 escape-prone tokens')

LABELS = rb'\b(CLOSED|DERIVED|CRITICAL PATH|PROGRAMME CONDITIONAL|OPTIONAL)\b'
bad = re.search(LABELS, payload)
print('label-vocabulary: ' + ('CLEAN' if not bad else repr(bad.group(0))))
assert not bad
fired = bool(re.search(LABELS, pk._inject(payload, b' DERIVED ')))
print('CTRL-%s label-vocabulary' % ('FIRED' if fired else 'DEAD'))
assert fired

post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert len(post) == len(pre) + len(payload)
print('POST slice check: OK')
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r1.tex'), 'wb').write(post)
open(os.path.join(HERE, 'payload_r1.crlf.tex'), 'wb').write(payload)
print('wrote spliced copy and CRLF payload')
