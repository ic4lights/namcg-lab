"""Item 220 r1: insert-only conditional paragraph in appH recording the P_* recompute of the
connection-sector conditions and the DtN comparison.  TeX backslash is written as '@' and converted
with bytes([92]); the only literal backslashes in this file are in the anchor construction via T().
The payload text lives in payload_src_r1.tex (read as bytes, converted by payload_kit.to_crlf_payload).
Every guard ships a positive control that must FIRE.  Writes appH-spliced-r1.tex (POST) and
splice-r1.txt (edit table) into this folder only.  Run from the repository root:
    python proposals/220-b-pstar-connection-conditions-dtn/splice220_r1.py
"""
import hashlib, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

BS = bytes([92])
T = lambda s: s.encode('ascii').replace(b'@', BS)
PRE_SHA, PRE_LEN = 'c3c1be54ee170af1ac6170a4666a02143a440f48', 1335270
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)

# insert-before anchor: the unique \paragraph opening the order-LUV^2 locality paragraph (appH L2725)
ANCHOR = T('@paragraph{Order @(@LUV^2@): locality of the coupling on the replica cover and the '
           'Gauss-law edge sector of the connection sector (conditional; not closure).}')
assert pre.count(ANCHOR) == 1, ('anchor count in PRE', pre.count(ANCHOR))

payload = pk.to_crlf_payload(open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read())
# payload must end with the scoped status sentence + blank line (paragraph separation before the anchor)
CLOSER = b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n'
assert payload.endswith(CLOSER), 'payload does not end with the scoped status closer'
# insert-only: the payload text is not already present
assert pre.count(payload) == 0, 'payload already present in PRE'

cfg = pk.GuardConfig(start=b'\\paragraph{', closer=CLOSER, closer_token=b'Problem~B remains open',
                     ascii_only=True, max_inline=90, closure_check=True, escape_checks=True)
pk.check_payload(payload, cfg)   # hygiene guards + every injected positive control; raises on failure

post = pk.splice_before(pre, ANCHOR, payload, require_blank_before=True)

# ---- POST accounting and teeth ----
assert post.count(ANCHOR) == 1, 'anchor must still occur exactly once'
assert post.count(payload) == 1, 'payload must occur exactly once in POST'
assert len(post) == len(pre) + len(payload), ('splice byte accounting', len(post), len(pre), len(payload))
# backslash survival: every backslash command in the payload survives into POST unchanged
cmds_pay = {}
for m in re.finditer(rb'\\[A-Za-z]+', payload):
    cmds_pay[m.group(0)] = cmds_pay.get(m.group(0), 0) + 1
cmds_post = {}
for m in re.finditer(rb'\\[A-Za-z]+', post):
    cmds_post[m.group(0)] = cmds_post.get(m.group(0), 0) + 1
for c, n in cmds_pay.items():
    assert cmds_post.get(c, 0) >= n, ('backslash command lost', c)
# inline-math delimiters balance in the payload span
assert payload.count(b'\\(') == payload.count(b'\\)'), ('inline-math unbalanced', payload.count(b'\\('), payload.count(b'\\)'))
# EOL / BOM / control bytes
assert not post.startswith(bytes([0xEF, 0xBB, 0xBF])), 'BOM'
assert post.count(b'\r\n') == pre.count(b'\r\n') + payload.count(b'\r\n'), 'CRLF count'
assert len(re.findall(rb'(?<!\r)\n', post)) == len(re.findall(rb'(?<!\r)\n', pre)), 'bare LF introduced'
assert all(32 <= c < 127 or c in (13, 10) for c in payload), 'control or non-ascii byte in payload'
# positive control for the splice teeth: a deliberately wrong anchor must NOT be found
assert pre.count(T('@paragraph{Order @(@LUV^2@): locality of the coupling on the replica cover XX')) == 0

open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'wb').write(post)
rep = pk.splice_report(pre, payload, post, ANCHOR)
rep_txt = rep if isinstance(rep, str) else ('\n'.join(rep) if isinstance(rep, list) else rep.decode('utf-8'))
with open(os.path.join(HERE, 'splice-r1.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write(rep_txt)
print('PRE  sha1 %s %d B' % (pk.sha1(pre), len(pre)))
print('POST sha1 %s %d B (delta %+d)' % (pk.sha1(post), len(post), len(post) - len(pre)))
print('payload %d B; backslash cmds in payload: %d distinct; anchor count POST %d'
      % (len(payload), len(cmds_pay), post.count(ANCHOR)))
print('SPLICE220 OK')