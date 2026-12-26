#!/usr/bin/env python3
"""Package 284 r2 payload generator. Run from the repository root:
    python proposals/284-a-selection-gauge-slice/make_payload_r2.py
Pins review-r1.md (sha1) and PRE, extracts the gatekeeper's five verbatim corrected snippets (the four ```latex
blocks of "## Corrected snippet"), builds payload_src_r2.tex from payload_src_r1.tex by exactly-once whole-line
replacements, asserts each snippet is present verbatim in the r2 source and that nothing else changed, runs the
kit guards (with positive controls), a backslash-survival guard and a label-vocabulary guard (each with its own
positive control), splices before Problem A's Missing-step paragraph, and writes the spliced copy into this folder.
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/284-a-selection-gauge-slice'
REVIEW = os.path.join(HERE, 'review-r1.md')
REVIEW_SHA1 = '59565d43440a8e84ffb7ef7fd3481d59865b6e3d'
SRC_R1_SHA1 = None  # recorded below at run time; r1 source is the r1-accepted mathematics
PRE_PATH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = 'a0582cdedd39f6b711b0d49c2ca081174da79a78'
PRE_LEN = 1589278
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'An error-controlled identification of the algebraic inclusion generated')
CLOSER = b'symbols outside the stated class, and close nothing in Problem~A.\r\n\r\n'

# ---- review pin and snippet extraction
rv = open(REVIEW, 'rb').read()
got = hashlib.sha1(rv).hexdigest()
print('review-r1.md sha1 %s %d B' % (got, len(rv)))
assert got == REVIEW_SHA1, 'review-r1.md pin mismatch'
rv = rv.replace(b'\r\n', b'\n')
sec = rv[rv.index(b'## Corrected snippet'):]
blocks = re.findall(rb'```latex\n(.*?)\n```', sec, re.S)
assert len(blocks) == 4, 'expected 4 latex blocks, got %d' % len(blocks)
snip_lines = [b.split(b'\n') for b in blocks]
assert [len(s) for s in snip_lines] == [1, 1, 2, 1], [len(s) for s in snip_lines]
SNIPPETS = [l for s in snip_lines for l in s]  # five verbatim sentences (findings 3, 4, 2, 1, 5)
assert len(SNIPPETS) == 5

# ---- r1 source and the whole lines each snippet replaces (identified by unique prefixes)
src1 = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read().replace(b'\r\n', b'\n')
print('payload_src_r1.tex sha1 %s %d B' % (hashlib.sha1(src1).hexdigest(), len(src1)))
lines = src1.split(b'\n')
PREFIXES = [
    b'To first order \\(Y_{h\'}-Y_h=',                       # finding 3
    b'is nonzero where \\(k_0k_1\\neq0\\), so \\(A_\\alpha=',  # finding 4
    b'At first order the critical condition on ',            # finding 2
    b'The weights of a background gauge term ',              # finding 1
    b'At first order the form \\(h\\), up to a positive factor', # finding 5
]
idx = []
for p in PREFIXES:
    hits = [i for i, l in enumerate(lines) if l.startswith(p)]
    assert len(hits) == 1, (p, hits)
    idx.append(hits[0])
assert idx[3] == idx[2] + 1, 'FP sentences must be consecutive'
new_lines = list(lines)
for i, s in zip(idx, SNIPPETS):
    assert new_lines[i] != s
    new_lines[i] = s
src2 = b'\n'.join(new_lines)
# nothing else changed
changed = [i for i in range(len(lines)) if lines[i] != new_lines[i]]
assert changed == sorted(idx) and len(lines) == len(new_lines)
for s in SNIPPETS:
    assert src2.count(s) == 1, 'snippet not present exactly once verbatim'
    assert src1.count(s) == 0
print('snippets verbatim in r2 source: 5/5; lines changed:', [i + 1 for i in changed])
# positive control: a one-byte alteration of a snippet must be detected
ctrl = src2.replace(b'is minus the ghost operator', b'is minus  the ghost operator', 1)
assert ctrl != src2
print('CTRL-%s snippet-verbatim' % ('FIRED' if any(ctrl.count(s) != 1 for s in SNIPPETS) else 'DEAD'))
assert any(ctrl.count(s) != 1 for s in SNIPPETS)
open(os.path.join(HERE, 'payload_src_r2.tex'), 'wb').write(src2)

# ---- payload and guards
pre = pk.read(PRE_PATH, sha1=PRE_SHA1, length=PRE_LEN)
src = src2
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(closer=CLOSER, closer_token=b'close nothing in Problem~A', cite_keys=set())
pk.check_payload(payload, cfg)

diff = pk.escape_survival(src, payload)
print('backslash-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
ctrl = payload.replace(b'\\rho', b'\rho', 1) if b'\\rho' in payload else payload.replace(b'\\theta', b'\theta', 1)
fired = bool(pk.escape_survival(src, ctrl))
print('CTRL-%s backslash-survival' % ('FIRED' if fired else 'DEAD'))
assert fired

LABELS = rb'\b(CLOSED|DERIVED|CRITICAL PATH|PROGRAMME CONDITIONAL|OPTIONAL)\b'
bad = re.search(LABELS, payload)
print('label-vocabulary: ' + ('CLEAN' if not bad else repr(bad.group(0))))
assert not bad
fired = bool(re.search(LABELS, pk._inject(payload, b' DERIVED ')))
print('CTRL-%s label-vocabulary' % ('FIRED' if fired else 'DEAD'))
assert fired

for s in SNIPPETS:
    assert payload.count(s) == 1
print('snippets verbatim in CRLF payload: 5/5')

post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert pre[i - 4:i] == b'\r\n\r\n'
print('POST slice check: OK')
out = os.path.join(HERE, 'appH-microscopic-proofs-spliced-r2.tex')
open(out, 'wb').write(post)
open(os.path.join(HERE, 'payload_r2.crlf.tex'), 'wb').write(payload)
print('wrote', out)
