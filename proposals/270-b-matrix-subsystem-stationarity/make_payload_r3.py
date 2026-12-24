r"""Proposal 270 r3 generator.  Builds payload_src_r3.tex from payload_src_r2.tex by replacing source lines 21-23
with the gatekeeper's corrected snippet, extracted verbatim from review-r2.md (drift control: byte equality
asserted), pins PRE (live appH), builds the CRLF payload, runs the kit guards plus own guards (html-entity,
backslash survival incl. the \rho -> CR trap, r1-only and r2-only wording absent, quote-check of every number and
of the exact order-l^2 statement against the saved script outputs), each with an injected positive control,
splices before the anchor and recomputes POST independently.  Run from the repository root:
    python proposals/270-b-matrix-subsystem-stationarity/make_payload_r3.py"""
import re, sys, hashlib
sys.path.insert(0, 'scripts')
import payload_kit as pk
D = 'proposals/270-b-matrix-subsystem-stationarity/'
PRE_SHA, PRE_LEN = '85ed18dc29cb0a38d499d0f9831d4d2f8344acca', 1524996
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
assert pre.count(ANCHOR) == 1, 'anchor count'
print('PRE', PRE_SHA, len(pre), 'anchor line', pk.line_of(pre, pre.index(ANCHOR)))
# ---- build the r3 source from r2 + the review-r2 corrected snippet (verbatim)
rev = open(D + 'review-r2.md', 'rb').read()
assert rev.count(b'## Corrected snippet') == 1
snip = rev.split(b'## Corrected snippet')[1].split(b'```latex\n', 1)[1].split(b'```', 1)[0]
assert snip.count(b'\n') == 5 and snip.endswith(b'\n')
src2 = open(D + 'payload_src_r2.tex', 'rb').read()
assert pk.sha1(src2) == '9c119bb4a46893f4e220ce2d3d121dfbbde9f5d1' and len(src2) == 4204, 'r2 source pin'
L2 = src2.split(b'\n')
OLD = L2[20:23]
assert OLD[0].startswith(b'\\emph{Order \\(\\ell^2\\).} On the directions of the preceding paragraph')
assert OLD[2].endswith(b'if and only if the') and L2[23].startswith(b'differential of \\(c\\) at'), OLD
src3 = b'\n'.join(L2[:20]) + b'\n' + snip + b'\n'.join(L2[23:])
L3 = src3.split(b'\n')
assert b'\n'.join(L3[20:25]) + b'\n' == snip, 'snippet drift'
assert L3[:20] == L2[:20] and L3[25:] == L2[23:], 'untouched lines changed'
open(D + 'payload_src_r3.tex', 'wb').write(src3)
print('SRC r2', pk.sha1(src2), len(src2), '-> r3', pk.sha1(src3), len(src3), '; snippet bytes', len(snip),
      'byte-equal to review-r2.md: True; lines 21-23 (r2) -> 21-25 (r3); all other lines identical')
bad = src3.replace(b'level set of', b'level sets of', 1)
assert b'\n'.join(bad.split(b'\n')[20:25]) + b'\n' != snip; print('CTRL-FIRED snippet-drift')
src = src3
assert b'\r' not in src and src.endswith(b'CONDITIONAL.\n')
payload = pk.to_crlf_payload(src)
# ---- kit guards (+ own html-entity guard)
HTML = ('html-entity', rb'&(?:amp|lt|gt|quot|nbsp|#\d+);')
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', extra_forbidden=[HTML])
pk.check_payload(payload, cfg)
assert 'html-entity' in pk.guards(pk._inject(payload, b' &amp; '), cfg); print('CTRL-FIRED html-entity (own guard)')
surv = pk.escape_survival(src, payload); assert not surv, surv
print('backslash survival: OK', len(re.findall(rb'\\[A-Za-z]+', payload)), 'commands')
assert pk.escape_survival(src, payload.replace(b'\\ell', b'ell', 1)), 'survival control dead'
print('CTRL-FIRED backslash-survival')
assert pk.escape_survival(src, payload.replace(b'\\rho', b'\rho', 1)), 'survival control (CR) dead'
print('CTRL-FIRED backslash-survival (\\rho -> CR)')
# ---- superseded wording must be absent: r1-only (F1, F3 of review-r1) and r2-only (F8 of review-r2)
def flat(p): return re.sub(rb'\s+', b' ', p)
R1ONLY = [b'second derivatives', b'first derivatives at', b'no coefficient that is a function of']
R2ONLY = [b'checked at the backgrounds below', b'On the directions of the preceding paragraph the values']
for name, lst, old in (('r1', R1ONLY, D + 'payload_src_r1.tex'), ('r2', R2ONLY, D + 'payload_src_r2.tex')):
    hit = [x for x in lst if x in flat(payload)]
    assert hit == [], (name, hit); print('%s-only wording: ABSENT %d phrases' % (name, len(lst)))
    oldp = pk.to_crlf_payload(open(old, 'rb').read())
    n = sum(x in flat(oldp) for x in lst)
    assert n == len(lst), (name, n); print('CTRL-FIRED %s-only wording (%s payload: %d/%d)' % (name, name, n, len(lst)))
# ---- quote-check: each quoted number/formula must be backed by the saved outputs
outs = {k: open(D + k).read() for k in ('ball_lemma_out.txt', 'exact_tangent_r3_out.txt', 'crho_span_out_5.txt',
                                         'crho_span_out_8.txt', 'crho_span_out_21.txt')}
span = '\n'.join(l for k in ('crho_span_out_5.txt', 'crho_span_out_8.txt', 'crho_span_out_21.txt')
                 for l in outs[k].splitlines() if l.startswith('seed='))
full = [float(x) for x in re.findall(r'RES_full=([0-9.]+)', span)]
dil = [float(x) for x in re.findall(r'RES_dilaton=([0-9.]+)', span)]
pcs = [float(x) for x in re.findall(r'PC=([0-9.e+-]+)', span)]
nul = [int(x) for x in re.findall(r'nullity=(\d+)', span)]
assert len(full) == 18 and len(dil) == 18, (len(full), len(dil))
et = outs['exact_tangent_r3_out.txt']
et_ok = ('E1 Euler residual (sum w dPf/dw - 2Pf) = 0' in et and 'E2 residual (|grad Pf|^2 - |w|^2) = 0' in et
         and et.count('rank dPf=1 dim ker dPf=5 drho on ker=[0] max|J| on ker=0 annihilator dim=1 rank[ann,dPf]=1') == 6
         and 'FIRED' in et and 'TOOTH omega0=0: dim ker dPf = 6' in et)
QUOTES = [
    (rb'\frac{2\pi}{3}\,\Delta c-\frac{2\pi}{9}\,c\,R', 'W1 area residual = 0' in outs['ball_lemma_out.txt']),
    (rb'-\frac{2\pi}{15}\,\ell^4c(p)\,\delta R_\Pi(p)+\frac{2\pi}{3}', 'W2 fixed-volume residual = 0' in outs['ball_lemma_out.txt']),
    (rb'e^{-2\varphi}(R-4\Delta\varphi-2\lvert\mathrm d\varphi\rvert^2)', outs['ball_lemma_out.txt'].count('C3 conformal residual') == 2
     and 'residual (seed 1) = 0;' in outs['ball_lemma_out.txt']),
    (b'About a constant block every constant \\(\\delta\\omega\\) that leaves \\(\\operatorname{Pf}\\omega\\) '
     b'unchanged to first order', et_ok),
    (b'fill the five-dimensional tangent space at \\(\\omega(p)\\) of the level set of \\(\\operatorname{Pf}\\omega\\)', et_ok),
    (rb'between \(0.24\) and \(0.71\)', abs(min(full) - 0.244) < 0.005 and abs(max(full) - 0.708) < 0.005),
    (rb'is not in the span either', min(dil) > 0.05),
    (rb'about one hundred directions', min(nul) >= 101 and max(nul) <= 103),
]
def quote_check(p):
    fp = flat(p)
    return [q for q, ok in QUOTES if flat(q) not in fp or not ok]
assert quote_check(payload) == [], quote_check(payload)
print('quote-check: CLEAN', len(QUOTES), 'quotes; RES_full range', min(full), max(full), '; RES_dilaton min', min(dil),
      '; PC max', max(pcs), '; exact order-l^2 statement backed by exact_tangent_r3_out.txt:', et_ok)
assert quote_check(payload.replace(rb'\(0.24\)', rb'\(0.42\)')), 'quote control dead'
print('CTRL-FIRED quote-check (0.42 injected)')
assert quote_check(payload.replace(b'five-dimensional', b'four-dimensional', 1)), 'quote control (tangent) dead'
print('CTRL-FIRED quote-check (four-dimensional injected)')
long_ = [i + 1 for i, l in enumerate(src.split(b'\n')) if len(l) > 120 and not l.startswith(b'\\paragraph{')]
assert not long_, long_; print('source lines <= 120 B (header exempt): OK')
# ---- splice
post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR); post2 = pre[:i] + payload + pre[i:]
assert post == post2 == pre.replace(ANCHOR, payload + ANCHOR, 1)
assert pre[i-4:i] == b'\r\n\r\n' and payload.endswith(b'CONDITIONAL.\r\n\r\n')
open(D + 'payload_r3_crlf.tex', 'wb').write(payload); open(D + 'appH-spliced-r3.tex', 'wb').write(post)
print('INS', pk.sha1(payload), len(payload), 'B CRLF', payload.count(b'\r\n'),
      'bare LF', payload.count(b'\n') - payload.count(b'\r\n'), 'bare CR', payload.count(b'\r') - payload.count(b'\r\n'),
      'ASCII', all(b < 128 for b in payload), 'BOM', payload.startswith(b'\xef\xbb\xbf'))
print('POST', pk.sha1(post), len(post), 'B; anchor now line', pk.line_of(post, post.index(ANCHOR)),
      '; payload lines', pk.line_of(post, i), '-', pk.line_of(post, post.index(ANCHOR)) - 1)
print('POST independent sha1', hashlib.sha1(pre[:i] + payload + pre[i:]).hexdigest(), 'len', len(pre) + len(payload))
