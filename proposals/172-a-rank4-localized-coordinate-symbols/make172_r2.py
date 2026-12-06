# -*- coding: utf-8 -*-
"""Item 172 r2 payload generator (r1 generator make172.py unchanged; differences: r2 file names, r2 source pin,
stale-text forbidden guards for review-r1 findings 1-3 with positive controls, \Xi_P required tokens).
Based on the r1 generator: pin PRE (current appH), load payload_src_r2.tex, run the kit guards and
their positive controls, a backslash-survival guard with its own controls, required-token, no-ref and
forbidden-token guards (each with a positive control), and the canonical splice directly before the
Problem A Missing-step paragraph (directly after the item-171 paragraph). Writes payload-r2.bin and
appH-spliced-r2.tex in the proposal folder. Run from the repo root:
    python proposals/172-a-rank4-localized-coordinate-symbols/make172_r2.py
All byte literals containing backslashes are raw (rb'...')."""
import sys, os, hashlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/172-a-rank4-localized-coordinate-symbols'
PRE_SHA1 = '19931a9aeb672a4609f7ca6bf4b94c75e2d8ed3c'
PRE_LEN = 1063463
ANCHOR = (rb'\paragraph{Missing step.}' + b'\r\n' +
          rb'An error-controlled identification of the algebraic inclusion generated')
PREV_TAIL = (rb'identify the algebraically generated set with \(H_D\) or \(U_{\mathrm{ent}}\), and it closes nothing in Problem~A.'
             + b'\r\n\r\n' + ANCHOR)

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
assert pre.count(ANCHOR) == 1, 'anchor not unique'
assert pre.count(PREV_TAIL) == 1, 'anchor not directly after the item-171 paragraph'
print('anchor unique; directly preceded by the item-171 closer: OK')
src = open(os.path.join(D, 'payload_src_r2.tex'), 'rb').read()
SRC_SHA1 = 'd69c4190f0651d13cdba1deeeb0e6226797c3972'
assert hashlib.sha1(src).hexdigest() == SRC_SHA1, 'payload_src_r2.tex hash drift'
print('payload_src_r2.tex sha1 %s %d B: pinned OK' % (hashlib.sha1(src).hexdigest(), len(src)))
payload = pk.to_crlf_payload(src)

FORBIDDEN = [
    ('forbid-kappa', rb'\\kappa'),                       # kappa is the ordering family Q^kappa
    ('forbid-delta', rb'\\delta'),                       # delta is the Weyl-pair shift; collar width is varpi
    ('forbid-comparative', rb'closer to'),
    ('forbid-old-closer', rb'remains OPEN'),
    ('forbid-calW-as-weyl', rb'\\mathcal W\('),          # \mathcal W is a window, never applied like W(.)
    ('stale-XP', rb'(?<![A-Za-z\\])X_P'),                  # finding 3: bracket term renamed \Xi_P
    ('stale-line', rb'vanishes only on a line'),            # finding 2
    ('stale-Nk-recorded', rb'\\\(N_k\\\) and \\\(Y_0\\\)\.'),  # finding 1: no recorded N_k window value
    ('stale-recorded-avg', rb'averages of the recorded coordinate-window values'),  # finding 1
]
cfg = pk.GuardConfig(
    closer=b'and it closes nothing in Problem~A.\r\n\r\n',
    closer_token=b'closes nothing in Problem~A',
    cite_keys=set(),
    extra_forbidden=FORBIDDEN,
)
pk.check_payload(payload, cfg)

for name, inj in (('forbid-kappa', rb' \(\kappa\) '), ('forbid-delta', rb' \(\delta\) '),
                  ('forbid-comparative', b' closer to '), ('forbid-old-closer', b' Problem~A remains OPEN. '),
                  ('forbid-calW-as-weyl', rb' \(\mathcal W(P)\) '), ('stale-XP', rb' \(X_P\) '),
                  ('stale-line', b' vanishes only on a line '), ('stale-Nk-recorded', rb' \(N_k\) and \(Y_0\). '),
                  ('stale-recorded-avg', b' averages of the recorded coordinate-window values ')):
    assert name in pk.guards(pk._inject(payload, inj), cfg), name + ' control did not fire'
    print('CTRL-FIRED %s (%s injected)' % (name, inj.decode().strip()))
assert not [n for n, _ in FORBIDDEN if n in pk.guards(pk._inject(payload, rb' \(\mathcal W_{s,t}\) '), cfg)]
print('negative control: injected \\mathcal W_{s,t} leaves the forbidden guards silent')

diff = pk.escape_survival(src, payload)
print('escape-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
assert rb'\Xi_P' in payload and rb'\varpi' in payload and rb'\varepsilon' in payload and rb'\beta' in payload and rb'\Upsilon' in payload
bad = payload.replace(rb'\varepsilon', b'\x0barepsilon', 1)
assert pk.escape_survival(src, bad), 'escape-survival control did not fire'
print('CTRL-FIRED escape-survival (\\varepsilon -> \\x0b control)')
bad2 = payload.replace(rb'\beta', b'\x08eta', 1)
assert pk.escape_survival(src, bad2), 'escape-survival control 2 did not fire'
print('CTRL-FIRED escape-survival (\\beta -> \\x08 control)')

REQ = (rb'X_kQ(\chi)=Q\bigl(\chi x_k+\tfrac{\mathrm i}{2}D_k\chi+B_2(x_k,\chi)\bigr)',
       rb'Y_kQ_*(\chi)=Q_*\bigl(\chi x_k+\tfrac{\mathrm i}{2}\Theta_{kl}(x_*)\,\partial_l\chi\bigr)',
       rb'Q(\chi x_k)=\tfrac12\bigl(X_kQ(\chi)+Q(\chi)X_k\bigr)-Q\bigl(B_2(x_k,\chi)\bigr)',
       rb'\tfrac14\sum_j[p_j,[X_{j+1},Q(\chi)]]',
       rb'\tfrac14\bigl([p_1,[X_3,Q(\chi)]]-[p_2,[X_2,Q(\chi)]]\bigr)',
       rb'-\frac{1}{(2\pi)^2}\int\{P_{\mathrm r},P_{\mathrm i}\}\,h^2\,\mathrm d^4y',
       rb'\iint\mathcal G_P(S,T)\,\mathrm d\mu_s(S)\,\mathrm d\mu_t(T)',
       rb'\frac{\varepsilon^{\,n-1}}{2^{n+1}\pi}\sum_{|\beta|=n}\frac{1}{\beta!}',
       rb'C\,\frac{\varepsilon^2}{\varpi}\Bigl(1+\frac{\varepsilon}{\varpi}\Bigr)^{2d-2}',
       rb'|\Xi_P|\le C\varepsilon\,\overline{\mathcal G}_P',
       rb'\Xi_P&=-\frac{1}{(2\pi)^2}',
       rb'\(X_0X_0-Y_0Y_0\), \(X_0X_2-Y_0Y_2\) and \(Y_0\) and of the frozen-model defects of the pairs \((0,0)\) and \((0,2)\); for \(N_k\) and the other pairs the values \(\mathcal G_P\) and \(\mathcal G^*_P\) are defined in the same way but not recorded in closed form.',
       b'are thus the profile averages of the coordinate-window values up to',
       b'since the affine factor vanishes only on a null set.',
       rb'\overline{\mathcal G}_P:=\iint',
       rb'&\le2c_P\bigl\|W(B_{\ge2})\bigr\|_{\mathrm{HS}}',
       rb'\overline{\mathcal G}_P\le(1+C\varpi)\,\mathcal G_P(s,t)',
       rb'(|1+\sigma\bar u_\zeta|\,|u_p|-1)/\varpi',
       b'is the change of localizer alone',
       b'The localizer has to match the window')
missing = [t for t in REQ if t not in payload]
print('required-tokens: ' + ('CLEAN' if not missing else repr(missing)))
assert not missing
assert any(t not in payload.replace(rb'\frac', b'\x0crac') for t in REQ)
assert any(t not in payload.replace(rb'\varpi', b'\\pi') for t in REQ)
print('CTRL-FIRED required-tokens (\\frac and \\varpi mutations)')
assert rb'\ref{' not in payload and rb'\cite' not in payload
assert rb'\ref{' in payload + rb'\ref{x}'
print('CTRL-FIRED no-ref guard')

post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
print('POST recomputed by slicing: OK')
open(os.path.join(D, 'payload-r2.bin'), 'wb').write(payload)
open(os.path.join(D, 'appH-spliced-r2.tex'), 'wb').write(post)
print('wrote payload-r2.bin and appH-spliced-r2.tex')
