# -*- coding: ascii -*-
# Item 150 r1 payload generator. PRE-pinned splice of the dictionary-free
# cuts paragraph into chapters/appH-microscopic-proofs.tex immediately before
# the Problem A "Missing step" paragraph; writes appH-spliced.tex in this
# folder (PRE is never modified) and prints the kit lines for the pack.
#
# Re-run (repo root): python -I proposals/150-a-dictionary-free-cut/make_payload_r1.py
# Expected invariants: 'payload guards: CLEAN', every CTRL-FIRED, one line
# 'escape-survival: clean', PRE/INS/POST sha1 lines, 'WROTE appH-spliced.tex'.
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '5d7f55f9ff82b8c96331b7d6ce1efe58e801b020'
PRE_LEN = 982654
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'An error-controlled identification')
CLOSER = b'or close Problem~A.\r\n\r\n'
CLOSER_TOKEN = b'release Problem~B from its dependence'

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE   read %s pinned sha1=%s len=%d' % (REL, PRE_SHA1, PRE_LEN))

src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
payload = pk.to_crlf_payload(src)

cfg = pk.GuardConfig(start=b'\\paragraph{', closer=CLOSER, closer_token=CLOSER_TOKEN,
                     labels={b'ass:dictionary', b'ass:emergent-op'},
                     ascii_only=True, allow_new_labels=False, max_inline=90)
pk.check_payload(payload, cfg)          # raises unless guards CLEAN and all controls FIRE

# backslash-survival (item 144): command multiset of the source equals the payload's
diff = pk.escape_survival(src, payload)
assert diff == {}, 'escape-survival diff: %r' % diff
print('escape-survival: clean (\\[A-Za-z]+ multiset of src == payload)')
# control: a eaten command must be reported
ctl = pk.escape_survival(payload, payload.replace(b'\\psi', b'Si', 1))
assert ctl and '\\psi' in ctl, 'escape-survival control did not fire'
print('CTRL-escape-survival FIRED (eaten \\psi reported: %r)' % (ctl['\\psi'],))

post = pk.splice_before(pre, ANCHOR, payload)
out = os.path.join(HERE, 'appH-spliced.tex')
open(out, 'wb').write(post)
pk.splice_report(pre, payload, post, ANCHOR)
assert post.count(CLOSER_TOKEN) == 1 and post.count(b'\\paragraph{Dictionary-free') == 1
print('WROTE %s (%d B)' % (out, len(post)))
