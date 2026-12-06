# -*- coding: utf-8 -*-
"""Item 170 r3 payload generator (copy of make170_r2.py, r2 file names -> r3, one extra required token): pin PRE, load payload source, run kit guards + controls,
backslash-survival guard, canonical splice before the Problem A Missing-step paragraph.
Writes proposals/170-.../appH-spliced-r3.tex (and payload-r3.bin). Run from the repo root.
All byte literals containing backslashes are raw (rb'...') -- item-144 lesson."""
import sys, os
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/170-a-rank4-general-symbol-product-control'
PRE_SHA1 = '8aae9bd8a8320d2906c250e60242f121a6db621a'
PRE_LEN = 1049262
ANCHOR = (rb'\paragraph{Missing step.}' + b'\r\n' +
          rb'An error-controlled identification of the algebraic inclusion generated')

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
src = open(os.path.join(D, 'payload_src_r3.tex'), 'rb').read()
payload = pk.to_crlf_payload(src)

cfg = pk.GuardConfig(
    closer=b'Problem~A remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL.\r\n\r\n',
    closer_token=b'Problem~A remains OPEN',
    cite_keys=set(),
)
pk.check_payload(payload, cfg)

# backslash-survival guard (item-144 lesson) with its own positive control
diff = pk.escape_survival(src, payload)
print('escape-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
assert rb'\varepsilon' in payload
bad = payload.replace(rb'\varepsilon', b'\x0barepsilon', 1)   # what a non-raw '\v' would do
assert pk.escape_survival(src, bad), 'escape-survival control did not fire'
print('CTRL-FIRED escape-survival')

# payload-specific guards with controls: required command tokens survive; no \ref / \cite
REQ = (rb'\varepsilon', rb'\Theta', rb'\ell', rb'\mathrm{HS}', rb'\partial', rb'\beta', rb'\Delta',
       rb'\mapsto', rb'\int', rb'\Psi', rb'Schwartz space', rb'fields \(D_k\)',
       rb'relative to \(\|Q(g)\|_{\mathrm{HS}}\), falls as')
missing = [t for t in REQ if t not in payload]
print('required-tokens: ' + ('CLEAN' if not missing else repr(missing)))
assert not missing
assert any(t not in payload.replace(rb'\partial', b'\x08artial') for t in REQ)
print('CTRL-FIRED required-tokens')
assert rb'\ref{' not in payload and rb'\cite' not in payload
assert rb'\ref{' in payload + rb'\ref{x}'
print('CTRL-FIRED no-ref guard')

post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
print('POST recomputed by slicing: OK')
open(os.path.join(D, 'payload-r3.bin'), 'wb').write(payload)
open(os.path.join(D, 'appH-spliced-r3.tex'), 'wb').write(post)
print('wrote payload-r3.bin and appH-spliced-r3.tex')
