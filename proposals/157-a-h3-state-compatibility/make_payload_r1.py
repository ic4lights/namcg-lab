#!/usr/bin/env python3
"""Item 157 r1 payload generator: guards (with injected positive controls), canonical splice,
byte pins. Run from the repository root with:
    python -I proposals/157-a-h3-state-compatibility/make_payload_r1.py
Uses scripts/payload_kit.py (selftest separately). Writes only inside the proposal folder.
NOTE: the bare heading `\\paragraph{Missing step.}` occurs 9 times in PRE and must never be used
as an anchor; the two-line anchor below is unique."""
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk                                              # noqa: E402

F = 'proposals/157-a-h3-state-compatibility/'
PRE_SHA = '3b8a0847add90974400a864fbdb4a8dc6bd87e8c'
PRE_LEN = 1006249
ANCHOR = b'\\paragraph{Missing step.}\r\nAn error-controlled identification'
ANCHOR_BYTE = 63921
CLOSER = b'and do not close Problem~A.\r\n\r\n'
CLOSER_TOKEN = b'do not close Problem~A.'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
assert pre.count(ANCHOR) == 1, 'two-line anchor not unique'
i = pre.index(ANCHOR)
assert i == ANCHOR_BYTE, 'anchor byte moved: %d' % i
assert pre[i - 4:i] == b'\r\n\r\n', 'anchor lacks blank-line join'
assert pre.count(b'\\paragraph{Missing step.}') == 9, 'bare heading count moved (anchor hazard)'
assert pre.count(CLOSER_TOKEN) == 8, 'closer token count in PRE moved: %d' % pre.count(CLOSER_TOKEN)
print('PRE %s %d B; ANCHOR unique at %d; CLOSER 8' % (PRE_SHA, PRE_LEN, i))

src = open(F + 'payload_src_r1.tex', 'rb').read()
assert b'\r' not in src, 'source must be LF'
assert not src.startswith(b'\xef\xbb\xbf')
payload = pk.to_crlf_payload(src)

diff = pk.escape_survival(src, payload)
assert diff == {}, 'backslash-survival failed: %r' % diff
print('ESCAPE-SURVIVAL OK (multiset of backslash commands src == payload)')

EXTRA = [
    ('ban-W-hash', rb'W\\#'),
    ('ban-W-hash-plain', rb'(?<!\\)W#'),
    ('ban-CWC', rb'CWC'),
    ('ban-even-in-sigma', rb'even in \\sigma'),
    ('ban-theta-even-in-sigma', rb'(?i)theta even in sigma'),
]
cfg = pk.GuardConfig(
    start=b'\\paragraph{',
    closer=CLOSER,
    closer_token=CLOSER_TOKEN,
    cite_keys=set(),                       # zero citations: any \\cite fires
    max_inline=61,
    token_counts={b'\\theta': 5, b'\\sigma': 1, b'\\eta': 2, b'\\rho': 0, b'\\Sigma': 3},
    extra_forbidden=EXTRA,
)
pk.check_payload(payload, cfg)             # raises unless clean AND every standard control FIRED

JUNK = b' \\(W\\#=CWC\\) '
PLAIN = b' \\(W#=CWC\\) '
EVEN = b' even in \\sigma '
THE = b' theta even in sigma '
INJECT = [
    ('ban-W-hash', JUNK, 100),
    ('ban-W-hash-plain', PLAIN, 100),
    ('ban-CWC', JUNK, 100),
    ('ban-even-in-sigma', EVEN, 100),
    ('ban-theta-even-in-sigma', THE, 100),
]
assert payload.count(CLOSER_TOKEN) == 1
nfired = nctrl = 0
for name, inj, j in INJECT:
    mut = payload[:j] + inj + payload[j:]
    nctrl += 1
    if name in pk.guards(mut, cfg):
        nfired += 1
        print('CTRL-CUSTOM FIRED %s' % name)
    else:
        print('CTRL-CUSTOM DEAD %s' % name)
assert nfired == nctrl, 'custom control dead'
print('CTRL-CUSTOM %d/%d' % (nfired, nctrl))

open(F + 'insert-r1.tex', 'wb').write(payload)
assert open(F + 'insert-r1.tex', 'rb').read() == payload, 'insert write byte mismatch'
assert payload == pk.to_crlf_payload(src)

post = pk.splice_before(pre, ANCHOR, payload)
assert post == pre[:i] + payload + pre[i:], 'splice/slice disagreement'
assert post.count(CLOSER_TOKEN) == 9, 'closer count POST != 9'
open(F + 'appH-spliced-r1.tex', 'wb').write(post)
assert open(F + 'appH-spliced-r1.tex', 'rb').read() == post

# hygiene re-counts on the spliced file (anchor/closer context intact)
assert post.count(ANCHOR) == 1 and post.index(ANCHOR) == i + len(payload)
for tok in (b'\\ref{', b'\\cite', b'\\label{'):
    assert payload.count(tok) == 0
pk.splice_report(pre, payload, post, ANCHOR)
print('POST closer token: 8 -> %d' % post.count(CLOSER_TOKEN))
print('DONE')
