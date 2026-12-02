# -*- coding: ascii -*-
# Item 151 r1 payload generator. Builds the CRLF payload from payload_src_r1.tex,
# runs the canonical payload_kit guards with their positive controls, splices the
# payload before the unique 'Missing step.' anchor of the LIVE appH file, writes
# appH-spliced.tex, and prints the PRE/INS/POST byte accounting.
# Re-run (repo root):
#   python -I proposals/151-a-windowed-response-cut/make_payload_r1.py
import sys

HERE = 'C:/Users/redgi/Projects/namcg-lab@gpu/proposals/151-a-windowed-response-cut'
ROOT = 'C:/Users/redgi/Projects/namcg-lab@gpu'
sys.path.insert(0, ROOT + '/scripts')
import payload_kit as pk

REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = 'c92e8ebec25081db01453ce50145c1e24c4eb70a'
PRE_LEN = 985546
ANCHOR = b'\\paragraph{Missing step.}\r\nAn error-controlled identification'
CLOSER = b'and they do not close Problem~A.\r\n\r\n'
CLOSER_TOKEN = b'half-plane symbol'

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)   # run from the repo root
src = open(HERE + '/payload_src_r1.tex', 'rb').read()
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(start=b'\\paragraph{', closer=CLOSER, closer_token=CLOSER_TOKEN,
                     labels={b'ass:dictionary', b'ass:emergent-op'},
                     ascii_only=True, allow_new_labels=False, max_inline=90)
pk.check_payload(payload, cfg)          # raises unless guards CLEAN and all controls FIRE

diff = pk.escape_survival(src, payload)
assert diff == {}, 'escape survival failed: %r' % diff
print('escape_survival(src, payload): equal command multisets')
ctl = pk.escape_survival(payload, payload.replace(b'\\psi', b'Si', 1))
assert ctl, 'escape_survival positive control did not fire'
print('escape_survival control FIRED: %r' % ctl)

post = pk.splice_before(pre, ANCHOR, payload)
assert len(post) == len(pre) + len(payload), (len(post), len(pre), len(payload))
assert post.count(CLOSER_TOKEN) == 1 and post.count(b'\\paragraph{Missing step.}') == pre.count(b'\\paragraph{Missing step.}')
open(HERE + '/appH-spliced.tex', 'wb').write(post)
pk.splice_report(pre, payload, post, ANCHOR)
print('WROTE %s/appH-spliced.tex' % HERE)
