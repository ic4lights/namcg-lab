r"""Proposal 266 r2 generator: pins PRE, builds the CRLF payload from payload_src_r2.tex, checks that the gatekeeper's
review-r1 corrected snippets (F1a, F1b, F2, F3) are present verbatim (whitespace-normalised) and that the replaced r1
wording is absent (forbidden-phrase guards, each with an injected positive control), checks F7's clause, runs the kit
guards (+ own html-entity, backslash-survival, quote-check guards with positive controls), splices before the anchor
and recomputes POST independently.
Run from the repository root:  python proposals/266-b-state-term-balance/make_payload_r2.py"""
import re, sys, hashlib
sys.path.insert(0, 'scripts')
import payload_kit as pk
D = 'proposals/266-b-state-term-balance/'
PRE_SHA, PRE_LEN = '6f43d09160d8c32a2de68688978f2a1cd94162cc', 1520568
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
assert pre.count(ANCHOR) == 1, 'anchor count'
print('PRE', PRE_SHA, len(pre), 'anchor line', pk.line_of(pre, pre.index(ANCHOR)))
src = open(D + 'payload_src_r2.tex', 'rb').read()
assert b'\r' not in src and src.endswith(b'CONDITIONAL.\n')
payload = pk.to_crlf_payload(src)
norm = lambda b: re.sub(rb'\s+', b' ', b).strip()
# ---- review-r1 snippets: (finding, replaced r1 text, required r2 text), copied verbatim from review-r1.md
SNIP = [
 ('F2', rb'(Riemann normal coordinates; the terms odd in \(r\) integrate to zero, and',
        rb'(Riemann normal coordinates; the terms of odd degree in these coordinates integrate to zero, and'),
 ('F1a', rb'In the form~\eqref{eq:first-law-zero} of Assumption~\ref{ass:EE}, stationarity on these balls at this order requires a term of the state whose first-order change cancels this integral for every \(p\) and \(n\).',
         rb'Under Assumption~\ref{ass:EE}, stationarity on these balls at this order therefore requires a further first-order contribution of the state to \(\delta S_D\) that cancels this integral for every \(p\) and \(n\).'),
 ('F1b', rb'A term carried by \(\rho\) and the torsion as a classical configuration of the fluctuations is therefore zero at first order; a balancing term requires a change of the covariance.',
         rb'Where \(\rho\) and the torsion are carried as a classical configuration of the fluctuations, their first-order change therefore contributes nothing to \(\delta S_D\), although their local energy changes; a balancing contribution requires a change of the covariance.'),
 ('F3', rb'and do not derive the coefficient \(c\), whose value depends on Problem~F, or Assumption~\ref{ass:EE}.',
        rb'and do not derive Assumption~\ref{ass:EE} or the coefficient \(c\), whose value depends on Problem~F.'),
]
F7 = rb'its metric stress as a function of \(G\) alone, defined as for'
# withdrawn r1 phrases (short forms, so that a re-wrap cannot hide them)
FORBID = [rb'terms odd in \(r\)', rb'requires a term of the state', rb'is therefore zero at first order',
          rb'a balancing term requires', rb'depends on Problem~F, or', rb'eq:first-law-zero', rb'A term carried by']
r1 = norm(open(D + 'payload_src_r1.tex', 'rb').read())
def snippet_check(p):
    q = norm(p); bad = []
    for tag, old, new in SNIP:
        if q.count(norm(new)) != 1: bad.append(tag + ':new-missing')
        if norm(old) in q: bad.append(tag + ':old-present')
    if q.count(F7) != 1: bad.append('F7')
    for f in FORBID:
        if f in q: bad.append(b'forbidden:' + f)
    return bad
rev = open(D + 'review-r1.md', 'rb').read()
for tag, old, new in SNIP: assert rev.count(b'`' + old + b'`') == 1 and rev.count(b'`' + new + b'`') == 1, tag + ' not verbatim in review-r1'
print('review-r1 Corrected snippet: F1a F1b F2 F3 old/new strings found verbatim (count 1 each)')
for tag, old, new in SNIP: assert norm(old) in r1, tag + ' replaced text not in r1 (snippet not copied verbatim?)'
for f in FORBID: assert f in r1, b'forbidden phrase not in r1: ' + f
print('r1 contains every replaced snippet and every forbidden phrase: OK')
assert snippet_check(payload) == [], snippet_check(payload)
print('snippet-check: CLEAN (F1a F1b F2 F3 present verbatim, r1 wording absent; F7 clause present;', len(FORBID), 'forbidden phrases absent)')
for tag, old, new in SNIP:
    assert snippet_check(norm(payload).replace(norm(new), norm(old))), tag
    print('CTRL-FIRED snippet', tag, '(r1 wording restored)')
for f in FORBID:
    assert snippet_check(payload + b' ' + f), f
print('CTRL-FIRED forbidden-phrase x', len(FORBID))
# ---- kit guards
HTML = ('html-entity', rb'&(?:amp|lt|gt|quot|nbsp|#\d+);')
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', extra_forbidden=[HTML])
pk.check_payload(payload, cfg)
ctrl = pk._inject(payload, b' &amp; ')
assert 'html-entity' in pk.guards(ctrl, cfg); print('CTRL-FIRED html-entity (own guard)')
surv = pk.escape_survival(src, payload); assert not surv, surv
print('backslash survival: OK', len(re.findall(rb'\\[A-Za-z]+', payload)), 'commands')
ctrl2 = payload.replace(b'\\zeta', b'zeta', 1)
assert pk.escape_survival(src, ctrl2), 'survival control dead'; print('CTRL-FIRED backslash-survival')
ctrl3 = payload.replace(b'\\rho', b'\rho', 1)  # \r eaten by a non-raw string
assert pk.escape_survival(src, ctrl3), 'survival control (CR) dead'; print('CTRL-FIRED backslash-survival (\\rho -> CR)')
# ---- quote-check: each quoted formula must be backed by a line of the saved script outputs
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
    for m in re.findall(rb'\\frac\{[^{}]*\}\{\d+\}', p):
        if m != rb'\frac{4\pi}{15}': bad.append(m)
    return bad
assert quote_check(payload) == [], quote_check(payload); print('quote-check: CLEAN', len(QUOTES), 'quotes')
assert quote_check(payload.replace(rb'\frac{4\pi}{15}', rb'\frac{8\pi}{15}')), 'quote control dead'
print('CTRL-FIRED quote-check (8pi/15 injected)')
# ---- line length of source (re-wrap discipline; header line exempt)
long_ = [i + 1 for i, l in enumerate(src.split(b'\n')) if len(l) > 120 and not l.startswith(b'\\paragraph{')]
assert not long_, long_; print('source lines <= 120 B (header exempt): OK')
# ---- splice
post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR); post2 = pre[:i] + payload + pre[i:]
assert post == post2 == pre.replace(ANCHOR, payload + ANCHOR, 1)
assert pre[i-4:i] == b'\r\n\r\n' and payload.endswith(b'CONDITIONAL.\r\n\r\n')
open(D + 'payload_r2_crlf.tex', 'wb').write(payload); open(D + 'appH-spliced-r2.tex', 'wb').write(post)
print('INS', pk.sha1(payload), len(payload), 'B CRLF', payload.count(b'\r\n'),
      'bare LF', payload.count(b'\n') - payload.count(b'\r\n'), 'bare CR', payload.count(b'\r') - payload.count(b'\r\n'),
      'ASCII', all(b < 128 for b in payload), 'BOM', payload.startswith(b'\xef\xbb\xbf'))
print('POST', pk.sha1(post), len(post), 'B; anchor now line', pk.line_of(post, post.index(ANCHOR)),
      '; payload lines', pk.line_of(post, i), '-', pk.line_of(post, post.index(ANCHOR)) - 1)
print('POST independent sha1', hashlib.sha1(pre[:i] + payload + pre[i:]).hexdigest(), 'len', len(pre) + len(payload))
