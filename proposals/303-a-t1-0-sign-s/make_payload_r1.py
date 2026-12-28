#!/usr/bin/env python3
"""Package 303 r1: build the appH payload, run kit guards + positive controls, backslash survival, splice.
Run from the repository root:  python proposals/303-a-t1-0-sign-s/make_payload_r1.py
Writes only inside proposals/303-a-t1-0-sign-s/."""
import os, re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/303-a-t1-0-sign-s'
PRE_SHA1, PRE_LEN = 'e23308cfbee821b4166329eeada55eaffda6d512', 1723546
ANCHOR = (b'\\paragraph{Missing step.}\r\nEither route of the Problem~A item of '
          b'Section~\\ref{sec:ch17-done}:')

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
assert pre.count(ANCHOR) == 1, 'anchor count %d' % pre.count(ANCHOR)
src = open(os.path.join(D, 'payload_src_appH_r1.tex'), 'rb').read()
payload = pk.to_crlf_payload(src)

cfg = pk.GuardConfig(closer=b'this paragraph does not close Problem~A.\r\n\r\n',
                     closer_token=b'does not close Problem~A',
                     token_counts={b'\\varphi': 12, b'\\bar': 14})
pk.check_payload(payload, cfg)

# backslash survival: command multiset of source == payload; positive control must fire
diff = pk.escape_survival(src, payload)
print('escape-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
eaten = payload.replace(b'\\rho', b'\r\nho', 1)
fired = bool(pk.escape_survival(src, eaten))
print('CTRL-%s escape-survival' % ('FIRED' if fired else 'DEAD'))
assert fired

# extra guard (own positive control): the paragraph must not adopt the scaffold g^(0) := G_rho
NO_R1C = rb'G_\\rho|G_\{\\rho\}|g\^\{\(0\)\}\s*:?=|scaffold'
assert not re.search(NO_R1C, payload), 'R1c wording present'
print('guard no-R1c: CLEAN')
ctrl = payload.replace(b'built on the cone', b'built on G_\\rho the cone', 1)
assert re.search(NO_R1C, ctrl)
print('CTRL-FIRED no-R1c')

post = pk.splice_before(pre, ANCHOR, payload)
assert post[:pre.index(ANCHOR)] == pre[:pre.index(ANCHOR)]
assert post[pre.index(ANCHOR) + len(payload):] == pre[pre.index(ANCHOR):]
open(os.path.join(D, 'payload_appH_r1.crlf.tex'), 'wb').write(payload)
open(os.path.join(D, 'appH-microscopic-proofs-spliced-r1.tex'), 'wb').write(post)
pk.splice_report(pre, payload, post, ANCHOR)
print('POST recomputed by slicing: sha1 %s  %d B' % (pk.sha1(pre[:pre.index(ANCHOR)] + payload + pre[pre.index(ANCHOR):]),
                                                    len(pre) + len(payload)))
