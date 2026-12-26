#!/usr/bin/env python3
"""Package 282 r1 payload generator. Run from the repository root:
    python proposals/282-a-nonconstant-jordan-cut/make_payload_r1.py
Pins PRE, builds the CRLF payload from payload_src_r1.tex, runs the kit guards (with positive controls),
a backslash-survival guard and a package-specific guard (with its own positive control), splices the payload
before Problem A's Missing-step paragraph and writes the spliced copy into this folder (never into chapters/).
"""
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/282-a-nonconstant-jordan-cut'
PRE_PATH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '0466aa29afde5b2609222458723229d7d1b9bd2a'
PRE_LEN = 1579262
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'An error-controlled identification of the algebraic inclusion generated')
CLOSER = b'derive the dictionary assumption, and close nothing in Problem~A.\r\n\r\n'

pre = pk.read(PRE_PATH, sha1=PRE_SHA1, length=PRE_LEN)
src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
payload = pk.to_crlf_payload(src)

cfg = pk.GuardConfig(closer=CLOSER, closer_token=b'close nothing in Problem~A', cite_keys=set())
pk.check_payload(payload, cfg)

# backslash-survival guard: command multiset of the source equals that of the payload
diff = pk.escape_survival(src, payload)
print('backslash-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
ctrl = payload.replace(b'\\rho', b'\rho', 1) if b'\\rho' in payload else payload.replace(b'\\theta', b'\theta', 1)
fired = bool(pk.escape_survival(src, ctrl))
print('CTRL-%s backslash-survival' % ('FIRED' if fired else 'DEAD'))
assert fired

# package guard: no status-label vocabulary may be introduced (the payload changes no label)
LABELS = rb'\b(CLOSED|DERIVED|CRITICAL PATH|PROGRAMME CONDITIONAL|OPTIONAL)\b'
bad = re.search(LABELS, payload)
print('label-vocabulary: ' + ('CLEAN' if not bad else repr(bad.group(0))))
assert not bad
fired = bool(re.search(LABELS, pk._inject(payload, b' DERIVED ')))
print('CTRL-%s label-vocabulary' % ('FIRED' if fired else 'DEAD'))
assert fired

post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
print('POST slice check: OK')
out = os.path.join(HERE, 'appH-microscopic-proofs-spliced-r1.tex')
open(out, 'wb').write(post)
open(os.path.join(HERE, 'payload_r1.crlf.tex'), 'wb').write(payload)
print('wrote', out)
