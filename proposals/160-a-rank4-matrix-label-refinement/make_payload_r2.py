# make_payload_r2.py -- item 160 round 2. Build payload/insert/spliced from
# live PRE; payload_kit guards with positive controls; idempotent.
# Run from repo root: python -I proposals/160-a-rank4-matrix-label-refinement/make_payload_r2.py
import sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

BS = chr(92).encode()
CR = pk.CRLF
FOL = 'proposals/160-a-rank4-matrix-label-refinement/'

src = open(FOL + 'payload_src_r2.tex', 'rb').read()
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(start=BS + b'paragraph{',
                     closer=b'close Problem~A.' + CR + CR,
                     closer_token=b'close Problem~A.',
                     cite_keys=None, ascii_only=True,
                     allow_new_labels=False, max_inline=53)
pk.check_payload(payload, cfg)
assert pk.escape_survival(src, payload) == {}, 'escape survival failed'

pre = pk.read('chapters/appH-microscopic-proofs.tex',
              sha1='aa23b6e2ae7e7cbcd378a8f6d66f2cd9f709e602',
              length=1014774)
anchor = BS + b'paragraph{Missing step.}' + CR + b'An error-controlled identification'
assert pre.count(anchor) == 1, 'anchor count %d' % pre.count(anchor)
assert pre.find(anchor) == 72446, 'anchor offset %d' % pre.find(anchor)

post = pk.splice_before(pre, anchor, payload)
post2 = pk.splice_before(pre, anchor, payload)
assert post == post2, 'splice not idempotent'
payload2 = pk.to_crlf_payload(src)
assert payload == payload2, 'payload build not idempotent'

open(FOL + 'insert-r2.tex', 'wb').write(payload)
open(FOL + 'appH-spliced-r2.tex', 'wb').write(post)
pk.splice_report(pre, payload, post, anchor)
assert post == pre[:72446] + payload + pre[72446:], 'byte-split identity failed'
print('IDEMPOTENT PASS')
