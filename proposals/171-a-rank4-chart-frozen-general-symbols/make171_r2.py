# -*- coding: utf-8 -*-
"""Item 171 r2 payload generator (copy of make171.py with r2 names): pin PRE, load payload_src_r2.tex
(itself pinned; produced by derive171_r2.py), run kit guards + controls, backslash-survival guard,
required-token and no-ref guards, and the r2 forbidden-token guard (no bare D_1/D_n, no \\kappa, no
'closer to', no 'remains OPEN'), each with a positive control; canonical splice before the Problem A
Missing-step paragraph (directly after the item-170 paragraph). Writes payload-r2.bin and
appH-spliced-r2.tex in the proposal folder. Run from the repo root. All byte literals containing
backslashes are raw (rb'...') -- item-144 lesson."""
import sys, os, re, hashlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/171-a-rank4-chart-frozen-general-symbols'
PRE_SHA1 = '352d3688db65e5bd11e5ba45e2de13c94e607286'
PRE_LEN = 1056058
SRC_SHA1 = 'd5618c4b435d5548ef40e22996818e003e442218'
ANCHOR = (rb'\paragraph{Missing step.}' + b'\r\n' +
          rb'An error-controlled identification of the algebraic inclusion generated')
PREV_TAIL = rb'and Problem~A remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL.' + b'\r\n\r\n' + ANCHOR

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
assert pre.count(ANCHOR) == 1, 'anchor not unique'
assert pre.count(PREV_TAIL) == 1, 'anchor not directly after the item-170 paragraph'
print('anchor unique; directly preceded by the item-170 closer: OK')
src = open(os.path.join(D, 'payload_src_r2.tex'), 'rb').read()
assert hashlib.sha1(src).hexdigest() == SRC_SHA1, 'payload_src_r2.tex hash drift'
print('payload_src_r2.tex sha1 %s %d B: pinned OK' % (SRC_SHA1, len(src)))
payload = pk.to_crlf_payload(src)

FORBIDDEN = [
    ('forbid-bare-D', rb'(?<!\\mathcal )(?<![A-Za-z\\])D_[0-9n]'),
    ('forbid-kappa', rb'\\kappa'),
    ('forbid-comparative', rb'closer to'),
    ('forbid-old-closer', rb'remains OPEN'),
]
cfg = pk.GuardConfig(
    closer=b'and it closes nothing in Problem~A.\r\n\r\n',
    closer_token=b'closes nothing in Problem~A',
    cite_keys=set(),
    extra_forbidden=FORBIDDEN,
)
pk.check_payload(payload, cfg)

# forbidden-token guard: the kit has no automatic control for extra_forbidden, so inject each here
for name, inj in (('forbid-bare-D', rb' \(D_1\) '), ('forbid-bare-D', rb' \|D_n\| '),
                  ('forbid-kappa', rb' \(\kappa(\sigma)\) '), ('forbid-comparative', b' closer to '),
                  ('forbid-old-closer', b' Problem~A remains OPEN. ')):
    assert name in pk.guards(pk._inject(payload, inj), cfg), name + ' control did not fire'
    print('CTRL-FIRED %s (%s injected)' % (name, inj.decode().strip()))
assert not [n for n, _ in FORBIDDEN if n in pk.guards(pk._inject(payload, rb' \(\mathcal D_1\) '), cfg)]
print('negative control: injected \\mathcal D_1 leaves forbid-bare-D silent')

# backslash-survival guard (item-144 lesson) with its own positive controls
diff = pk.escape_survival(src, payload)
print('escape-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
assert rb'\varepsilon' in payload and rb'\bar\zeta' in payload and rb'\mathcal D_1' in payload and rb'\gamma(' in payload
bad = payload.replace(rb'\varepsilon', b'\x0barepsilon', 1)   # what a non-raw '\v' would do
assert pk.escape_survival(src, bad), 'escape-survival control did not fire'
print('CTRL-FIRED escape-survival (\\varepsilon -> \\x0b control)')
bad2 = payload.replace(rb'\bar\zeta', b'\x08ar\\zeta', 1)    # what a non-raw '\b' would do
assert pk.escape_survival(src, bad2), 'escape-survival control 2 did not fire'
print('CTRL-FIRED escape-survival (\\bar -> \\x08 control)')

# payload-specific required tokens (central displays and the r2 wording survive) and no \ref/\cite
REQ = (rb'x=M\circ\phi', rb'\frac{\bar\zeta}{\bar\zeta_*}', rb'\gamma(\sigma)=(3-3\sigma+\sigma^2)/(3(1-\sigma)^3)',
       rb'\frac{\sigma\,\gamma(\sigma)^{1/2}}{2\pi}', rb'\sigma(1+\sigma)\gamma(\sigma)^{1/2}',
       rb'L_\sigma=\frac{\|\Psi\circ\phi_\sigma\|_A\,n_\Phi+\|\Phi\|_A\,n_\Psi}{\|\Psi\|_{L^2}}',
       rb'\bigl(\sigma\,\gamma(\sigma)^{1/2}L_\sigma+K_N\varepsilon^N\bigr)',
       rb'\Gamma=\sigma\mathrm e^{\mathrm i\vartheta_*}\bar u_\zeta', rb'\frac{\sigma}{2(1-\sigma)}',
       rb'\varepsilon\sigma=\ell/t', rb'Q(x_k)-Q_*(x_k)=N_k',
       rb'\mathcal D_1=\tfrac{\mathrm i}{2}', rb'\|\mathcal D_1\|_{L^2}\le', rb'\frac{\|\mathcal D_n\|_{L^2}}{\|\Psi\|_{L^2}}',
       rb'\(\mathcal D_n\) is \(B^1_n(', rb'Each \(\mathcal D_n\) vanishes',
       b'The chart products can also be compared with the chart quantization of the frozen products,',
       rb'is thus at most of order \(\varepsilon\sigma=\ell/t\)', rb'is at most of order \(\sigma\).')
missing = [t for t in REQ if t not in payload]
print('required-tokens: ' + ('CLEAN' if not missing else repr(missing)))
assert not missing
assert any(t not in payload.replace(rb'\frac', b'\x0crac') for t in REQ)
assert any(t not in payload.replace(rb'\mathcal D', b'\\cal D') for t in REQ)
print('CTRL-FIRED required-tokens (\\frac and \\mathcal D mutations)')
assert payload.count(rb'\mathcal D') == 6 and payload.count(rb'\gamma(\sigma)') == 6
print('rename counts: \\mathcal D x6, \\gamma(\\sigma) x6: OK')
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
