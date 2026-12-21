r"""
Item 250 r1 - payload generator (run from the repository root).

    python -I proposals/250-f-conformal-continuation-gsign/gen_payload_250.py

Pins PRE by sha1 and length, loads the payload source, runs the shared kit
guards (each with its injected positive control), splices canonically before
the unique anchor, recomputes POST by slicing, and writes the spliced file
into this proposal folder for the out-of-repo compile certificate.

No repository file is written by this script.
"""
import hashlib
import os
import re
import sys
from collections import Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk  # noqa: E402

REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '13063fed2770c2fb4d1c0144194d463a05bfb258'
PRE_LEN = 1400946
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'payload_src_r1.tex')
OUT = os.path.join(HERE, 'appH-spliced.tex')
ANCHOR = b'\\paragraph{Conditional gauge-fixed Hermitian block in the compact'

CLOSER = b'Problem~F remains open and PROGRAMME CONDITIONAL.\r\n\r\n'

# ---------------------------------------------------------------- 1. read + pin
pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE   pinned: sha1 %s  %d B' % (PRE_SHA1, PRE_LEN))

raw = open(SRC, 'rb').read()
payload = pk.to_crlf_payload(raw)

# ---------------------------------------------------------------- 2. backslash-survival guard
# The payload is built from a file, not from a Python string literal, so no
# escape can be eaten between source and payload; this guard proves that
# rather than assuming it, and the injected control below proves it fires.
RX = rb'\\[A-Za-z]+'


def cmultiset(b):
    return Counter(re.findall(RX, b))


a = cmultiset(raw)
b = cmultiset(payload)
diff = {k.decode('latin-1'): (a[k], b[k]) for k in set(a) | set(b) if a[k] != b[k]}
print('GUARD backslash-survival: %s' % ('CLEAN' if not diff else repr(diff)))
assert not diff, 'payload backslash commands differ from source: %r' % diff
mut = payload.replace(rb'\paragraph{', rb'paragraph{', 1)   # injected corruption
bm = cmultiset(mut)
dm = sorted({k.decode('latin-1') for k in set(a) | set(bm) if a[k] != bm[k]})
print('CTRL-backslash-survival %s (%s)' % ('FIRED' if dm else 'DEAD', dm))
assert dm, 'backslash-survival guard is vacuous'

# ---------------------------------------------------------------- 3. kit guards + controls
cfg = pk.GuardConfig(closer=CLOSER, closer_token=b'Problem~F remains open')
pk.check_payload(payload, cfg)

# ---------------------------------------------------------------- 4. canonical splice
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)

# POST recomputed independently by slicing (splice POST accounting)
i = pre.index(ANCHOR)
assert post == pre[:i] + payload + pre[i:]
assert len(post) == len(pre) + len(payload), 'POST byte accounting'
print('POST  recomputed by slicing: %d B = %d B + %d B' % (len(post), len(pre), len(payload)))

open(OUT, 'wb').write(post)
print('wrote %s (%d B, sha1 %s)'
      % (os.path.relpath(OUT, ROOT), len(post), hashlib.sha1(post).hexdigest()))
print('PAYLOAD OK')