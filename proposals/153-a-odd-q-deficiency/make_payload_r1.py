# -*- coding: ascii -*-
# Item 153 r1 payload generator. Builds the CRLF payload from payload_src_r1.tex,
# runs the canonical payload_kit guards with their positive controls, splices the
# payload before the unique 'Missing step.' anchor of the LIVE appH file (the same
# anchor item 152 used; item 152's paragraph is now part of PRE), writes
# appH-spliced-r1.tex, and prints the PRE/INS/POST byte accounting.
# Re-run (repo root):
#   python -I proposals/153-a-odd-q-deficiency/make_payload_r1.py
import sys

HERE = 'C:/Users/redgi/Projects/namcg-lab@gpu/proposals/153-a-odd-q-deficiency'
ROOT = 'C:/Users/redgi/Projects/namcg-lab@gpu'
sys.path.insert(0, ROOT + '/scripts')
import payload_kit as pk

REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '4784a654933237b123c49a1b3b25c42e6f875fe2'
PRE_LEN = 991682
ANCHOR = b'\\paragraph{Missing step.}\r\nAn error-controlled identification'
CLOSER = b'they do not close Problem~A.\r\n\r\n'
CLOSER_TOKEN = b'boundary-type'   # single body token, not the heading: the kit control
# injects at the first space after byte 12, which lands inside the heading


pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)   # run from the repo root
assert pre.count(b'Odd powers of') == 0, 'heading token not unique in PRE'
src = open(HERE + '/payload_src_r1.tex', 'rb').read()
assert src.endswith(b'\n\n'), 'payload source must end with a blank line (CRLFCRLF join)'
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(start=b'\\paragraph{', closer=CLOSER, closer_token=CLOSER_TOKEN,
                     labels=set(),            # payload carries no ref/eqref targets
                     cite_keys=set(),         # payload carries no citations
                     ascii_only=True, allow_new_labels=False, max_inline=90,
                     token_counts={b'\\kappa': 1, b'\\mu': 7, b'\\nu': 8,
                                   b'\\lambda': 27, b'\\sigma': 9})
pk.check_payload(payload, cfg)          # raises unless guards CLEAN and all controls FIRE
print('check_payload: guards CLEAN, all injected controls FIRED')

diff = pk.escape_survival(src, payload)
assert diff == {}, 'escape survival failed: %r' % diff
print('escape_survival(src, payload): equal command multisets')
ctl = pk.escape_survival(payload, payload.replace(b'\\nu', b'XU', 1))
assert ctl, 'escape_survival positive control did not fire'
print('escape_survival control FIRED: %r' % ctl)

# join guard: payload must end with closer CRLF CRLF and the anchor must keep a
# blank line before it in POST (positive control: strip one CR and require fire)
assert payload.endswith(CLOSER)
badpl = payload[:-2]
try:
    pk.splice_before(pre, ANCHOR, badpl)
    fired_join = False
except AssertionError:
    fired_join = True
assert fired_join, 'closer blank-line guard control did not fire'
print('join-guard control FIRED: payload without CRLFCRLF rejected by splice_before')

post = pk.splice_before(pre, ANCHOR, payload)
assert len(post) == len(pre) + len(payload), (len(post), len(pre), len(payload))
assert post.count(CLOSER_TOKEN) == 1
assert post.count(b'\\paragraph{Missing step.}') == pre.count(b'\\paragraph{Missing step.}')
i = post.index(payload)
assert post[i - 4:i] == b'\r\n\r\n' and post[i + len(payload):i + len(payload) + 4] != b'\r\n\r\n\r\n'
print('PASS join: blank line before payload, single blank line before the anchor')
open(HERE + '/appH-spliced-r1.tex', 'wb').write(post)
pk.splice_report(pre, payload, post, ANCHOR)
print('WROTE %s/appH-spliced-r1.tex' % HERE)
