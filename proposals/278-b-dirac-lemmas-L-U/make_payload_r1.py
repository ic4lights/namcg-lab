r"""Proposal 278 r1 generator (run from the repository root):
    python proposals/278-b-dirac-lemmas-L-U/make_payload_r1.py
- pins the live PRE of chapters/appH-microscopic-proofs.tex (bib untouched: no \cite in the payload);
- two in-line corrections in the item-277 paragraph (OLD spans exactly once, CRLF bytes), then one new paragraph
  spliced immediately before the single interface-deformed-cone anchor;
- payload_kit guards with all positive controls, plus own guards with injected positive controls: html-entity,
  backslash survival (\rVert, \frac, \Gamma, synthetic \rho), 'sketched' absent from the item-277 paragraph after the
  edit, quote-check of numerical claims against the saved script outputs;
- POST recomputed independently by slicing.
"""
import hashlib, re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/278-b-dirac-lemmas-L-U/'
PRE_SHA, PRE_LEN = 'c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5', 1567674
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
P277 = b'\\paragraph{The Dirac relative heat trace for a curved closed boundary at the constant block, and its first'
OLD1 = (b'phase; the trace-norm estimates, from finite propagation speed and the local trace ideals of the resolvent, are only'
        b'\r\nsketched here.')
NEW1 = (b'phase; the trace-norm estimates, from finite propagation speed and the local trace ideals of the resolvent, are'
        b'\r\nwritten out in the next paragraph.')
OLD2 = (b'constant proper-time limits; the\r\ntrace-norm estimates of the localisation and of the remainders of the Duhamel '
        b'expansion are sketched, not written out.')
NEW2 = (b'constant proper-time limits; the\r\ntrace-norm estimates of the localisation and of the remainders of the Duhamel '
        b'expansion are those of the next\r\nparagraph, with the inputs stated there.')

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
assert pre.count(ANCHOR) == 1 and pre.count(P277) == 1
i277, ia = pre.index(P277), pre.index(ANCHOR)
assert i277 < ia and pre.rfind(b'\\paragraph{', 0, ia) == i277
for old in (OLD1, OLD2):
    assert pre.count(old) == 1 and i277 < pre.index(old) < ia, old[:40]
assert pre[i277:ia].count(b'sketched') == 2 and pre.count(b'sketched') == 2
assert pre[:ia].endswith(b'CONDITIONAL.\r\n\r\n')
print('PRE appH', PRE_SHA, len(pre), '| item-277 paragraph line', pk.line_of(pre, i277), '| anchor line', pk.line_of(pre, ia))
print('OLD1 line %d, OLD2 line %d, each exactly once inside the item-277 paragraph; "sketched" occurs only there (2)'
      % (pk.line_of(pre, pre.index(OLD1)), pk.line_of(pre, pre.index(OLD2))))

src = open(D + 'payload_src_r1.tex', 'rb').read()
assert b'\r' not in src and src.endswith(b'CONDITIONAL.\n')
print('SRC', pk.sha1(src), len(src), 'max line', max(len(l) for l in src.split(b'\n')))
payload = pk.to_crlf_payload(src)
open(D + 'payload_r1_crlf.tex', 'wb').write(payload)

cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', cite_keys=set())
pk.check_payload(payload, cfg)
for name, blk in (('NEW1', NEW1), ('NEW2', NEW2)):
    assert blk.isascii() and b'\n' not in blk.replace(b'\r\n', b'') and b'  ' not in blk
    assert max(len(l) for l in blk.split(b'\r\n')) <= 124
print('in-line blocks NEW1/NEW2: ASCII, CRLF only, no double space, lines <= 124')

# ---- own guards with positive controls
def html_entity(p):
    return re.search(rb'&(?:gt|lt|amp|quot|#\d+);', p) is not None
assert not html_entity(payload) and b'\\le' in payload
assert html_entity(payload.replace(b'\\le', b'&lt;=', 1))
print('own guard html-entity: CLEAN; CTRL-FIRED html-entity')

assert pk.escape_survival(src, payload) == {}
ncmd = len(re.findall(rb'\\[A-Za-z]+', payload))
for good, bad in ((b'\\rVert', b'\rVert'), (b'\\frac', b'\x0crac'), (b'\\Gamma', b'Gamma')):
    assert good in payload
    assert pk.escape_survival(src, payload.replace(good, b'@@', 1).replace(b'@@', bad, 1)) != {}, good
synth = b'x \\(\\rho\\) y\n'
sp_ = pk.to_crlf_payload(synth)
assert pk.escape_survival(synth, sp_) == {} and pk.escape_survival(synth, sp_.replace(b'\\rho', b'\rho', 1)) != {}
print('backslash survival: OK %d commands; CTRL-FIRED (\\rVert -> CR); CTRL-FIRED (\\frac -> FF); '
      'CTRL-FIRED (\\Gamma -> lost backslash); CTRL-FIRED (\\rho -> CR, synthetic)' % ncmd)

# ---- splice: two in-line corrections, then the insertion
mid = pk.replace_once(pre, OLD1, NEW1)
mid = pk.replace_once(mid, OLD2, NEW2)
post = pk.splice_before(mid, ANCHOR, payload)
ip, ja = post.index(P277), post.index(ANCHOR)
seg277 = post[ip:post.index(b'\\paragraph{The trace-norm estimates for the curved closed boundary')]
def sketched_left(seg):
    return seg.count(b'sketched')
assert sketched_left(seg277) == 0 and post.count(b'sketched') == 0
assert sketched_left(seg277 + b' sketched') == 1
print('own guard "sketched" removed from the item-277 paragraph and from the file: CLEAN; CTRL-FIRED sketched')
assert post.count(b'next paragraph') >= 1 and seg277.count(b'next paragraph') == 1 and seg277.count(b'next\r\nparagraph') == 1
open(D + 'appH-spliced-r1.tex', 'wb').write(post)

# ---- quote-check: numerical statements of the payload backed by saved outputs
outs = {k: open(D + k + '_out.txt').read() for k in ('normal_model', 'fps_tail', 'klp_teeth', 'constants_cells')}
for k, o in outs.items():
    assert 'ALL PASS' in o and 'Traceback' not in o and 'FAIL' not in o.replace('SOME FAIL', ''), k
flat = payload.replace(b'\r\n', b' ')
quotes = [
    (b'\\(c_E=\\max_{0\\le x\\le1/2}2^x/\\Gamma(1-x)<1.005\\)', 'PASS N2 c_E := max_[0,1/2] 2^a/Gamma(1-a) = 1.003957', 'normal_model'),
    (b'The regular Bessel orders give at most the free', 'PASS N1 S(z) <= 1 on grid (diamagnetic)', 'normal_model'),
    (b'\\le c_Ez^{-\\lvert a\\rvert}\\)', 'PASS N2 a=0.499 sup z^a E_a', 'normal_model'),
    (b'is exactly \\(a^2\\) for every \\(s\\)', 'PASS N3 a=0.4500 relative trace per block', 'normal_model'),
    (b'whose absolute integral grows like \\(1/(1-2\\lvert a\\rvert)\\)', 'PASS N4-tooth one-derivative', 'normal_model'),
    (b'\\(4\\pi t\\,k_t\\le3(1+t/\\rho^2)\\)', 'PASS C3b proved bound', 'constants_cells'),
    (b'speed at most \\(v=1/(1-\\kappa\\delta)\\)', 'PASS C1 kd=0.4142 symbol norm', 'constants_cells'),
    (b'\\(b=(1+C_0)/(1-\\alpha)\\)', 'PASS C2 ||(1-K_prod)w|| <= b', 'constants_cells'),
    (b'which does not depend on \\(\\delta/\\sqrt s\\)', 'PASS C5 p=5', 'constants_cells'),
    (b'\\(O(\\kappa^2A_G)+O(\\sqrt s)\\)', 'PASS C6 second order, principal x principal = A*kappa**2', 'constants_cells'),
    (b'(1+R)^{12+j}e^{-R^2/16\\theta}', 'PASS T2 M=6 j=2 C finite', 'fps_tail'),
    (b'with a term of order \\((s/L^2)^{\\lvert a\\rvert}\\)', 'PASS K2-tooth a - Tr ~ t^{a}', 'klp_teeth'),
]
for q, backing, k in quotes:
    assert flat.count(q) >= 1, q
    assert backing in outs[k], backing
alt = flat.replace(b'<1.005\\)', b'<1\\)')
assert alt.count(quotes[0][0]) == 0 and 'N2-tooth 2^a/Gamma(1-a) <= 1 is false' in outs['normal_model']
print('quote-check: %d quotes present and backed; CTRL-FIRED quote-check (c_E<1 has a refuting tooth)' % len(quotes))

# ---- report and independent POST
pk.splice_report(mid, payload, post, ANCHOR)
i1 = pre.index(OLD1); m1 = pre[:i1] + NEW1 + pre[i1 + len(OLD1):]
i2 = m1.index(OLD2); m2 = m1[:i2] + NEW2 + m1[i2 + len(OLD2):]
k = m2.index(ANCHOR); post2 = m2[:k] + payload + m2[k:]
assert post2 == post
assert len(post2) == PRE_LEN + len(NEW1) - len(OLD1) + len(NEW2) - len(OLD2) + len(payload)
assert post2[k - 4:k] == b'\r\n\r\n' and post2[k + len(payload) - 4:k + len(payload)] == b'\r\n\r\n'
assert post2.count(b'\r') == post2.count(b'\r\n') == post2.count(b'\n')
print('DELTA OLD1->NEW1 %+d B, OLD2->NEW2 %+d B, INS %d B' % (len(NEW1) - len(OLD1), len(NEW2) - len(OLD2), len(payload)))
print('POST recomputed by slicing: OK', hashlib.sha1(post2).hexdigest(), len(post2))
print('cites: none; labels: none added; bib unchanged')
