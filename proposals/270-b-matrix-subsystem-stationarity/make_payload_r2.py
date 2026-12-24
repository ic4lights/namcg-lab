r"""Proposal 270 r2 generator.  Builds payload_src_r2.tex from payload_src_r1.tex by replacing source lines 42-45
with the gatekeeper's corrected snippet, extracted verbatim from review-r1.md (drift control: byte equality
asserted), pins PRE (live appH), builds the CRLF payload, runs the kit guards plus own guards (html-entity,
backslash survival incl. the \rho -> CR trap, r1-only wording absent, quote-check of every number against the
saved script outputs), each with an injected positive control, splices before the anchor and recomputes POST
independently.  Run from the repository root:
    python proposals/270-b-matrix-subsystem-stationarity/make_payload_r2.py"""
import re, sys, hashlib
sys.path.insert(0, 'scripts')
import payload_kit as pk
D = 'proposals/270-b-matrix-subsystem-stationarity/'
PRE_SHA, PRE_LEN = '85ed18dc29cb0a38d499d0f9831d4d2f8344acca', 1524996
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
assert pre.count(ANCHOR) == 1, 'anchor count'
print('PRE', PRE_SHA, len(pre), 'anchor line', pk.line_of(pre, pre.index(ANCHOR)))
# ---- build the r2 source from r1 + the review's corrected snippet (verbatim)
rev = open(D + 'review-r1.md', 'rb').read()
assert rev.count(b'## Corrected snippet') == 1
snip = rev.split(b'## Corrected snippet')[1].split(b'```latex\n', 1)[1].split(b'```', 1)[0]
assert snip.count(b'\n') == 2 and snip.endswith(b'\n')
src1 = open(D + 'payload_src_r1.tex', 'rb').read()
print("SRC r1 sha1 (read as is)", pk.sha1(src1))
L1 = src1.split(b'\n')
OLD = L1[41:45]
assert OLD[0].startswith(b'constant block both functionals') and OLD[3] == b'contains its second derivatives.', OLD
src2 = b'\n'.join(L1[:41]) + b'\n' + snip + b'\n'.join(L1[45:])
L2 = src2.split(b'\n')
assert b'\n'.join(L2[41:43]) + b'\n' == snip, 'snippet drift'
assert L2[:41] == L1[:41] and L2[43:] == L1[45:], 'untouched lines changed'
open(D + 'payload_src_r2.tex', 'wb').write(src2)
print('SRC r1', pk.sha1(src1), len(src1), '-> r2', pk.sha1(src2), len(src2), '; snippet bytes', len(snip),
      'byte-equal to review-r1.md: True; lines 42-45 (r1) -> 42-43 (r2); all other lines identical')
# drift control: a one-byte change of the snippet must be caught
bad = src2.replace(b'no such coefficient', b'no such coefficients', 1)
assert b'\n'.join(bad.split(b'\n')[41:43]) + b'\n' != snip; print('CTRL-FIRED snippet-drift')
src = src2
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
# ---- r1-only wording must be absent (F1, F3)
R1ONLY = [b'second derivatives', b'first derivatives at', b'no coefficient that is a function of']
def r1only(p):
    flat = re.sub(rb'\s+', b' ', p)
    return [w for w in R1ONLY if w in flat]
assert r1only(payload) == [], r1only(payload); print('r1-only wording: ABSENT', len(R1ONLY), 'phrases')
assert len(r1only(pk.to_crlf_payload(src1))) == 3, 'r1-only control dead'; print('CTRL-FIRED r1-only wording (r1 payload: 3/3)')
# ---- quote-check: each quoted number/formula must be backed by the saved outputs
outs = {k: open(D + k).read() for k in ('ball_lemma_out.txt', 'rank_check_out.txt', 'crho_span_out_5.txt',
                                         'crho_span_out_8.txt', 'crho_span_out_21.txt')}
span = '\n'.join(l for k in ('crho_span_out_5.txt', 'crho_span_out_8.txt', 'crho_span_out_21.txt')
                 for l in outs[k].splitlines() if l.startswith('seed='))
full = [float(x) for x in re.findall(r'RES_full=([0-9.]+)', span)]
dil = [float(x) for x in re.findall(r'RES_dilaton=([0-9.]+)', span)]
pcs = [float(x) for x in re.findall(r'PC=([0-9.e+-]+)', span)]
nul = [int(x) for x in re.findall(r'nullity=(\d+)', span)]
assert len(full) == 18 and len(dil) == 18, (len(full), len(dil))
QUOTES = [
    (rb'\frac{2\pi}{3}\,\Delta c-\frac{2\pi}{9}\,c\,R', 'W1 area residual = 0' in outs['ball_lemma_out.txt']),
    (rb'-\frac{2\pi}{15}\,\ell^4c(p)\,\delta R_\Pi(p)+\frac{2\pi}{3}', 'W2 fixed-volume residual = 0' in outs['ball_lemma_out.txt']),
    (rb'e^{-2\varphi}(R-4\Delta\varphi-2\lvert\mathrm d\varphi\rvert^2)', outs['ball_lemma_out.txt'].count('C3 conformal residual') == 2
     and 'residual (seed 1) = 0;' in outs['ball_lemma_out.txt']),
    (rb'five-dimensional tangent space', 'SUMMARY max 1-|cos| = 4.3e-09' in outs['rank_check_out.txt']),
    (rb'between \(0.24\) and \(0.71\)', abs(min(full) - 0.244) < 0.005 and abs(max(full) - 0.708) < 0.005),
    (rb'is not in the span either', min(dil) > 0.05),
    (rb'about one hundred directions', min(nul) >= 101 and max(nul) <= 103),
]
def quote_check(p):
    return [q for q, ok in QUOTES if q not in p or not ok]
assert quote_check(payload) == [], quote_check(payload)
print('quote-check: CLEAN', len(QUOTES), 'quotes; RES_full range', min(full), max(full), '; RES_dilaton min', min(dil),
      '; PC max', max(pcs))
assert quote_check(payload.replace(rb'\(0.24\)', rb'\(0.42\)')), 'quote control dead'
print('CTRL-FIRED quote-check (0.42 injected)')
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
