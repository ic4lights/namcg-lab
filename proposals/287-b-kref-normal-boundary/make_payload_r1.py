#!/usr/bin/env python3
"""Package 287 r1 payload generator. Run from the repository root:
    python proposals/287-b-kref-normal-boundary/make_payload_r1.py
Pins PRE (appH). CRLF conversion, kit guards with positive controls, backslash-survival and single-status-phrase
guards (each with its own positive control), a guard that the payload does not use the phrase 'preceding paragraph'
for anything but the item-199 paragraph it follows (checked by position), splice before the 'Replica insertion
identity' paragraph, i.e. directly after the paragraph 'Boundary terms of the reference modular Hamiltonian and the
vacua of neighbouring backgrounds', spliced copy and CRLF payload in this folder.
"""
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/287-b-kref-normal-boundary'
PRE_PATH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '3aa45e0ba8ae645d9308567a0eee02d87d2afe94'
PRE_LEN = 1607401
ANCHOR = b'\\paragraph{Replica insertion identity (conditional; not closure).}\r\n'
PREV_TITLE = (b'\\paragraph{Boundary terms of the reference modular Hamiltonian and the vacua of neighbouring '
              b'backgrounds (derivation within the class; bounded obstruction; not closure).}\r\n')
CLOSER = b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n'

pre = pk.read(PRE_PATH, sha1=PRE_SHA1, length=PRE_LEN)
assert pre.count(ANCHOR) == 1, 'anchor not unique'
assert pre.count(PREV_TITLE) == 1, 'item-199 paragraph title not unique'
i_anchor = pre.index(ANCHOR)
i_prev = pre.index(PREV_TITLE)
between = pre[i_prev:i_anchor]
assert between.count(b'\\paragraph{') == 1, 'a paragraph sits between the item-199 paragraph and the anchor'
print('anchor follows the item-199 paragraph directly: OK')

src_b = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
payload = pk.to_crlf_payload(src_b)
if not payload.endswith(b'\r\n\r\n'):
    payload = payload + b'\r\n'
cfg = pk.GuardConfig(closer=CLOSER, closer_token=b'Problem~B remains open')
pk.check_payload(payload, cfg)

diff = pk.escape_survival(src_b, payload)
print('backslash-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
ctrl = payload.replace(b'\\rho', b'\rho', 1)
assert ctrl != payload
fired = bool(pk.escape_survival(src_b, ctrl))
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

# 'preceding two/three paragraphs' would miscount after the splice: only 'the preceding paragraph' is allowed
PREC = rb'preceding\s+(two|three|four)\s+paragraphs'
print('preceding-count guard: %s' % (re.findall(PREC, payload) or 'CLEAN'))
assert not re.search(PREC, payload)
ctrl = pk._inject(payload, b' the preceding two paragraphs ')
fired = bool(re.search(PREC, ctrl))
print('CTRL-%s preceding-count' % ('FIRED' if fired else 'DEAD'))
assert fired

# the paragraph after the splice must not refer back with 'preceding paragraph' (it would now point at the payload)
after = pre[i_anchor:i_anchor + 6000]
nxt = after.find(b'\\paragraph{', 10)
first_after = after[:nxt if nxt > 0 else len(after)]
print('next paragraph refers to "preceding paragraph": %s' % (b'preceding paragraph' in first_after))
assert b'preceding paragraph' not in first_after

post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert pre[i - 4:i] == b'\r\n\r\n'
print('POST slice check: OK')
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r1.tex'), 'wb').write(post)
open(os.path.join(HERE, 'payload_r1.crlf.tex'), 'wb').write(payload)
print('wrote spliced copy and CRLF payload')
