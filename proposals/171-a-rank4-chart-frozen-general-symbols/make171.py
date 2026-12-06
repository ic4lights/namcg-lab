# -*- coding: utf-8 -*-
"""Item 171 r1 payload generator: pin PRE, load payload source, run kit guards + controls,
backslash-survival guard, required-token and no-ref guards (each with a positive control),
canonical splice before the Problem A Missing-step paragraph (i.e. directly after the item-170
paragraph). Writes payload-r1.bin and appH-spliced-r1.tex in the proposal folder. Run from the
repo root. All byte literals containing backslashes are raw (rb'...') -- item-144 lesson."""
import sys, os
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/171-a-rank4-chart-frozen-general-symbols'
PRE_SHA1 = '352d3688db65e5bd11e5ba45e2de13c94e607286'
PRE_LEN = 1056058
ANCHOR = (rb'\paragraph{Missing step.}' + b'\r\n' +
          rb'An error-controlled identification of the algebraic inclusion generated')
PREV_TAIL = rb'and Problem~A remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL.' + b'\r\n\r\n' + ANCHOR

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
assert pre.count(ANCHOR) == 1, 'anchor not unique'
assert pre.count(PREV_TAIL) == 1, 'anchor not directly after the item-170 paragraph'
print('anchor unique; directly preceded by the item-170 closer: OK')
src = open(os.path.join(D, 'payload_src_r1.tex'), 'rb').read()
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
assert rb'\varepsilon' in payload and rb'\bar\zeta' in payload
bad = payload.replace(rb'\varepsilon', b'\x0barepsilon', 1)   # what a non-raw '\v' would do
assert pk.escape_survival(src, bad), 'escape-survival control did not fire'
print('CTRL-FIRED escape-survival (\\varepsilon -> \\x0b control)')
bad2 = payload.replace(rb'\bar\zeta', b'\x08ar\\zeta', 1)    # what a non-raw '\b' would do
assert pk.escape_survival(src, bad2), 'escape-survival control 2 did not fire'
print('CTRL-FIRED escape-survival (\\bar -> \\x08 control)')

# payload-specific required tokens (the central displays survive) and no \ref/\cite
REQ = (rb'x=M\circ\phi', rb'\frac{\bar\zeta}{\bar\zeta_*}', rb'\kappa(\sigma)=(3-3\sigma+\sigma^2)/(3(1-\sigma)^3)',
       rb'\frac{\sigma\,\kappa(\sigma)^{1/2}}{2\pi}', rb'\sigma(1+\sigma)\kappa(\sigma)^{1/2}',
       rb'L_\sigma=\frac{\|\Psi\circ\phi_\sigma\|_A\,n_\Phi+\|\Phi\|_A\,n_\Psi}{\|\Psi\|_{L^2}}',
       rb'\bigl(\sigma\,\kappa(\sigma)^{1/2}L_\sigma+K_N\varepsilon^N\bigr)',
       rb'\Gamma=\sigma\mathrm e^{\mathrm i\vartheta_*}\bar u_\zeta', rb'\frac{\sigma}{2(1-\sigma)}',
       rb'\varepsilon\sigma=\ell/t', rb'Q(x_k)-Q_*(x_k)=N_k')
missing = [t for t in REQ if t not in payload]
print('required-tokens: ' + ('CLEAN' if not missing else repr(missing)))
assert not missing
assert any(t not in payload.replace(rb'\frac', b'\x0crac') for t in REQ)
print('CTRL-FIRED required-tokens')
assert rb'\ref{' not in payload and rb'\cite' not in payload
assert rb'\ref{' in payload + rb'\ref{x}'
print('CTRL-FIRED no-ref guard')

post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
print('POST recomputed by slicing: OK')
open(os.path.join(D, 'payload-r1.bin'), 'wb').write(payload)
open(os.path.join(D, 'appH-spliced-r1.tex'), 'wb').write(post)
print('wrote payload-r1.bin and appH-spliced-r1.tex')
