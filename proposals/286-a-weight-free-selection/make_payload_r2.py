#!/usr/bin/env python3
"""Package 286 r2 payload generator. Run from the repository root:
    python proposals/286-a-weight-free-selection/make_payload_r2.py
Pins PRE and review-r1.md, derives payload_src_r2.tex from payload_src_r1.tex (pinned) by applying the two
gatekeeper corrected snippets (M1, m1) verbatim, each exactly once, then converts to CRLF, runs the kit guards
(with positive controls), a backslash-survival guard and a label-vocabulary guard (each with its own positive
control), splices before Problem A's Missing-step paragraph, and writes the spliced copy here.
"""
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/286-a-weight-free-selection'
PRE_PATH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '4229cd7b8fd9b746a8eed2227b22d63335d5c71e'
PRE_LEN = 1600277
REVIEW_SHA1 = '96fbfa8d3bf50b484349cd4c31a1a68841497e7f'
SRC1_SHA1 = 'd0da313b362fca63126e3aab7ba2e05eed09b973'
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'An error-controlled identification of the algebraic inclusion generated')
PREV_CLOSER = b'symbols outside the stated class, and close nothing in Problem~A.\r\n\r\n'
CLOSER = b'depend on \\(h\\), and close nothing in Problem~A.\r\n\r\n'

# Gatekeeper snippets (review-r1.md, "Corrected snippet"), verbatim; leading "... " of M1 is the elision marker.
M1_SNIP = (b'... on each component for some \\(\\xi>0\\) are the nonzero multiples of \\(w\\); on the Euclidean '
           b'section the positive ones are positive definite and, by the scale invariance of the preceding '
           b'paragraph, select one tuple.')
M1_OLD = (b'on each component for some \\(\\xi>0\\) are the multiples of \\(w\\); by the scale invariance of the '
          b'preceding paragraph they select one tuple.')
M1_NEW = M1_SNIP[len(b'... '):]
m1_SNIP = b'The determinant and the connectedness of the identity component make the factor \\(1\\),'
m1_OLD = b'The determinant makes the factor \\(1\\),'
m1_NEW = m1_SNIP

review = pk.read(os.path.join(HERE, 'review-r1.md'), sha1=REVIEW_SHA1)
for name, snip in (('M1', M1_SNIP), ('m1', m1_SNIP)):
    assert review.count(snip) == 1, name
    print('review-r1 snippet %s present verbatim (once)' % name)

pre = pk.read(PRE_PATH, sha1=PRE_SHA1, length=PRE_LEN)
assert pre.count(ANCHOR) == 1
i = pre.index(ANCHOR)
assert pre[i - len(PREV_CLOSER):i] == PREV_CLOSER, 'anchor must directly follow the weights paragraph closer'
print('anchor unique; directly follows the weights-paragraph closer')

src1 = pk.read(os.path.join(HERE, 'payload_src_r1.tex'), sha1=SRC1_SHA1)
src = src1
for name, old, new in (('M1', M1_OLD, M1_NEW), ('m1', m1_OLD, m1_NEW)):
    src = pk.replace_once(src, old, new)
    assert src.count(new) == 1, name
    print('applied %s exactly once' % name)
assert len(src) == len(src1) + (len(M1_NEW) - len(M1_OLD)) + (len(m1_NEW) - len(m1_OLD))
# nothing else changed: undo the two edits and recover r1 byte-for-byte
assert src.replace(M1_NEW, M1_OLD).replace(m1_NEW, m1_OLD) == src1
print('r2 source differs from r1 only by M1 and m1')
open(os.path.join(HERE, 'payload_src_r2.tex'), 'wb').write(src)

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
for tok in (b'\\theta_0', b'\\eta', b'\\delta', b'\\xi', b'\\epsilon', b'\\mathsf a', b'\\mathrm{SO}'):
    assert payload.count(tok) == src.count(tok) > 0, tok
print('token counts src == payload for 7 escape-prone tokens')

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
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r2.tex'), 'wb').write(post)
open(os.path.join(HERE, 'payload_r2.crlf.tex'), 'wb').write(payload)
print('wrote payload_src_r2.tex, spliced copy and CRLF payload')
