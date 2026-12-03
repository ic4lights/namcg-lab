# make_payload_r1.py -- item 160 r1: guards + canonical splice + byte report.
# Run from repo root: python -I proposals/160-a-rank4-matrix-label-refinement/make_payload_r1.py
import sys, os
sys.path.insert(0, 'scripts')
import payload_kit as pk
FOLDER = 'proposals/160-a-rank4-matrix-label-refinement'
BS = chr(92).encode()
CR = pk.CRLF
src = open(os.path.join(FOLDER, 'payload_src_r1.tex'), 'rb').read()
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(start=BS + b'paragraph{',
                     closer=b'close Problem~A.' + CR + CR,
                     closer_token=b'close Problem~A.',
                     cite_keys=None,
                     ascii_only=True,
                     allow_new_labels=False,
                     max_inline=53)
pk.check_payload(payload, cfg)
d = pk.escape_survival(src, payload)
assert d == {}, ('escape_survival diff', d)
print('escape_survival: CLEAN')
pre = pk.read('chapters/appH-microscopic-proofs.tex',
              sha1='aa23b6e2ae7e7cbcd378a8f6d66f2cd9f709e602', length=1014774)
anchor = BS + b'paragraph{Missing step.}' + CR + b'An error-controlled identification'
post = pk.splice_before(pre, anchor, payload)
open(os.path.join(FOLDER, 'insert-r1.tex'), 'wb').write(payload)
open(os.path.join(FOLDER, 'appH-spliced-r1.tex'), 'wb').write(post)
pk.splice_report(pre, payload, post, anchor)
print('WROTE insert-r1.tex appH-spliced-r1.tex')
