r"""Proposal 266 r1 generator: pins PRE, builds the CRLF payload, runs the kit guards (+ own html-entity guard and
quote-check with positive controls), splices before the anchor and recomputes POST independently.
Run from the repository root:  python proposals/266-b-state-term-balance/make_payload_r1.py"""
import re, sys, hashlib
sys.path.insert(0, 'scripts')
import payload_kit as pk
D = 'proposals/266-b-state-term-balance/'
PRE_SHA, PRE_LEN = '6f43d09160d8c32a2de68688978f2a1cd94162cc', 1520568
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
assert pre.count(ANCHOR) == 1, 'anchor count'
print('PRE', PRE_SHA, len(pre), 'anchor line', pk.line_of(pre, pre.index(ANCHOR)))
src = open(D + 'payload_src_r1.tex', 'rb').read()
assert b'\r' not in src and src.endswith(b'CONDITIONAL.\n')
payload = pk.to_crlf_payload(src)
HTML = ('html-entity', rb'&(?:amp|lt|gt|quot|nbsp|#\d+);')
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', extra_forbidden=[HTML])
pk.check_payload(payload, cfg)
ctrl = pk._inject(payload, b' &amp; ')
assert 'html-entity' in pk.guards(ctrl, cfg); print('CTRL-FIRED html-entity (own guard)')
surv = pk.escape_survival(src, payload); assert not surv, surv; print('backslash survival: OK',
      len(re.findall(rb'\\[A-Za-z]+', payload)), 'commands')
ctrl2 = payload.replace(b'\\zeta', b'\nzeta' if False else b'zeta', 1)
assert pk.escape_survival(src, ctrl2), 'survival control dead'; print('CTRL-FIRED backslash-survival')
# quote-check: each quoted number must be backed by a line of the saved script outputs
chm = open(D + 'chm_moment_out.txt').read(); tre = open(D + 'tree_stress_out.txt').read()
QUOTES = [(rb'\frac{4\pi}{15}\,\ell^4X(p)+O(\ell^6)', ['expected 4*pi*X0/15: True', 'lowest power of l: 6 (must be 6)'], chm),
          (rb'\zeta=(\ell^2-r^2)/(2\ell)', ['TOOTH weight (l^2-r^2)/l gives 8*pi*X0/15'], chm),
          (rb'\frac{c}{2\pi}', ['M3 balance identity holds: True'], chm),
          (rb'=-\frac{2}{\rho}\Bigl(\eta_{\mu\nu}-\tfrac14G_{\mu\nu}G^{\alpha\beta}\eta_{\alpha\beta}\Bigr)', ['T1+T2 PASS'], tre),
          (rb'traceless', ['trace = 0'], tre),
          (rb'(\det G)^{1/4}', ['Weyl invariance L(cG)=L(G): True', 'TOOTH exponent 1/2: Weyl invariance False'], tre)]
def quote_check(p):
    bad = []
    for q, ev, out in QUOTES:
        if q not in p or not all(e in out for e in ev): bad.append(q)
    nums = set(re.findall(rb'\\frac\{(\d*\\?[a-z]*)\}\{(\d+)\}', p))
    if not nums <= {(b'4\\pi', b'15'), (b'2', b'\\rho')} | set(): pass
    for m in re.findall(rb'\\frac\{[^{}]*\}\{\d+\}', p):
        if m not in (rb'\frac{4\pi}{15}',): bad.append(m)
    return bad
assert quote_check(payload) == [], quote_check(payload); print('quote-check: CLEAN', len(QUOTES), 'quotes')
assert quote_check(payload.replace(rb'\frac{4\pi}{15}', rb'\frac{8\pi}{15}')), 'quote control dead'
print('CTRL-FIRED quote-check (8pi/15 injected)')
post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR); post2 = pre[:i] + payload + pre[i:]
assert post == post2 == pre.replace(ANCHOR, payload + ANCHOR, 1)
open(D + 'payload_r1_crlf.tex', 'wb').write(payload); open(D + 'appH-spliced-r1.tex', 'wb').write(post)
print('INS', pk.sha1(payload), len(payload), 'B CRLF', payload.count(b'\r\n'))
print('POST', pk.sha1(post), len(post), 'B; anchor now line', pk.line_of(post, post.index(ANCHOR)),
      '; payload lines', pk.line_of(post, i), '-', pk.line_of(post, post.index(ANCHOR)) - 1)
print('POST independent sha1', hashlib.sha1(pre[:i] + payload + pre[i:]).hexdigest())
