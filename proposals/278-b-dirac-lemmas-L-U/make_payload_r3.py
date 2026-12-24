r"""Proposal 278 r3 generator (run from the repository root):
    python proposals/278-b-dirac-lemmas-L-U/make_payload_r3.py
r3 = r2 with the review-r2 '## Corrected snippet' applied VERBATIM (finding 1, P2-3 naming clash):
- the two fences (OLD, NEW) are extracted from review-r2.md (sha1 pinned); OLD must occur exactly once in
  payload_src_r2.tex (sha1 pinned) and NEW byte-equal exactly once in payload_src_r3.tex; nothing else changes
  (src3 == src2.replace(OLD, NEW) and the length delta equals len(NEW) - len(OLD));
- drift controls: one-byte drift in review-r2, in the NEW fence or in src2 must fire;
- the r2-only wording 'The first variation at \(\tau=0\)' must be absent from src3 (with a control);
- item-277 in-line replacements OLD1->NEW1, OLD2->NEW2 unchanged from r2 (NEW1/NEW2 from review-r1.md F0/F1, pinned);
- payload_kit guards with all positive controls; own guards html-entity, backslash survival (incl. synthetic
  \rho), 'sketched' exactly once inside NEW2, quote-check; POST recomputed independently by slicing.
"""
import hashlib, re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/278-b-dirac-lemmas-L-U/'
PRE_SHA, PRE_LEN = 'c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5', 1567674
REV1_SHA = '0cb0ae671b97ad7848789eeab6d7a388b79dbfc6'
REV2_SHA = 'e1624e87d3dffc1c477ee7909f150302c5ca26a3'
SRC2_SHA = 'd2ff7fc00579608425069b78089b3c36acd2bb27'
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
P277 = b'\\paragraph{The Dirac relative heat trace for a curved closed boundary at the constant block, and its first'
NEWP = b'\\paragraph{The trace-norm estimates for the curved closed boundary'
OLD1 = (b'phase; the trace-norm estimates, from finite propagation speed and the local trace ideals of the resolvent, are only'
        b'\r\nsketched here.')
OLD2 = (b'constant proper-time limits; the\r\ntrace-norm estimates of the localisation and of the remainders of the Duhamel '
        b'expansion are sketched, not written out.')
R2_WORDING = b'The first variation at \\(\\tau=0\\)'


def fences(rev):
    t = rev.decode('utf-8')
    t = t[t.index('## Corrected snippet'):]
    return [f.encode('ascii') for f in re.findall(r'```\n(.*?)\n```', t, re.S)]


def build_src3(src2, old, new):
    assert src2.count(old) == 1, 'OLD not exactly once in src2'
    return src2.replace(old, new, 1)


rev2 = open(D + 'review-r2.md', 'rb').read()
assert pk.sha1(rev2) == REV2_SHA, 'review-r2.md drifted'
G = fences(rev2)
assert len(G) == 2
OLD, NEW = G
assert OLD.count(b'\n') == 1 and NEW.count(b'\n') == 1
print('review-r2.md sha1 %s: 2 fenced blocks (OLD %d B, NEW %d B, two lines each)' % (REV2_SHA, len(OLD), len(NEW)))

src2 = open(D + 'payload_src_r2.tex', 'rb').read()
assert pk.sha1(src2) == SRC2_SHA
src3 = build_src3(src2, OLD, NEW)
assert src3.count(NEW) == 1 and src3.count(OLD) == 0 and len(src3) - len(src2) == len(NEW) - len(OLD)
i = src2.index(OLD)
assert src3[:i] == src2[:i] and src3[i + len(NEW):] == src2[i + len(OLD):]
assert src3.count(R2_WORDING) == 0 and src2.count(R2_WORDING) == 1
assert src3.count(b'For \\(T_n\\) the derivative in') == 1
open(D + 'payload_src_r3.tex', 'wb').write(src3)
print('SRC3', pk.sha1(src3), len(src3), 'max line', max(len(l) for l in src3.split(b'\n')),
      '| OLD once in src2 (line %d), NEW verbatim once in src3, prefix/suffix identical, delta %+d B'
      % (src2[:i].count(b'\n') + 1, len(src3) - len(src2)))
print('r2-only wording "The first variation at \\(\\tau=0\\)" absent from src3: OK')

# drift controls
try:
    assert pk.sha1(rev2.replace(b'For \\(T_n\\)', b'For  \\(T_n\\)', 1)) == REV2_SHA; raise SystemExit('DEAD')
except AssertionError:
    pass
bad = build_src3(src2, OLD, NEW.replace(b'derivative in', b'derivative  in'))
assert bad.count(NEW) == 0 and bad != src3
try:
    build_src3(src2.replace(b'The first variation', b'The first  variation'), OLD, NEW); raise SystemExit('DEAD')
except AssertionError:
    pass
assert pk.sha1(src2 + b' ') != SRC2_SHA
assert (src3.replace(NEW, OLD) ).count(R2_WORDING) == 1   # absent-control: reverting reintroduces the r2 wording
print('CTRL-FIRED review-r2 sha drift; CTRL-FIRED NEW-fence drift (NEW not byte-equal); CTRL-FIRED src2 drift '
      '(OLD not found); CTRL-FIRED r2-wording absent-control (revert reintroduces it)')

# item-277 replacements (unchanged from r2)
rev1 = open(D + 'review-r1.md', 'rb').read()
assert pk.sha1(rev1) == REV1_SHA
F = fences(rev1)
assert len(F) == 5
NEW1 = F[0].replace(b'\n', b'\r\n')
NEW2 = F[1].replace(b'\n', b'\r\n')
assert NEW1.startswith(OLD1[:100]) and NEW2.startswith(OLD2[:60])

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
assert pre.count(ANCHOR) == 1 and pre.count(P277) == 1
i277, ia = pre.index(P277), pre.index(ANCHOR)
assert i277 < ia and pre.rfind(b'\\paragraph{', 0, ia) == i277
for old in (OLD1, OLD2):
    assert pre.count(old) == 1 and i277 < pre.index(old) < ia, old[:40]
assert pre.count(b'sketched') == 2 and pre[:ia].endswith(b'CONDITIONAL.\r\n\r\n')
print('PRE appH', PRE_SHA, len(pre), '| item-277 paragraph line', pk.line_of(pre, i277), '| anchor line', pk.line_of(pre, ia))
print('OLD1 line %d, OLD2 line %d, each exactly once inside the item-277 paragraph (spans unchanged from r2)'
      % (pk.line_of(pre, pre.index(OLD1)), pk.line_of(pre, pre.index(OLD2))))

assert b'\r' not in src3 and src3.endswith(b'CONDITIONAL.\n')
payload = pk.to_crlf_payload(src3)
open(D + 'payload_r3_crlf.tex', 'wb').write(payload)
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', cite_keys=set())
pk.check_payload(payload, cfg)
for name, blk in (('NEW1', NEW1), ('NEW2', NEW2)):
    assert blk.isascii() and b'\n' not in blk.replace(b'\r\n', b'') and b'  ' not in blk
    assert max(len(l) for l in blk.split(b'\r\n')) <= 124
print('in-line blocks NEW1/NEW2: ASCII, CRLF only, no double space, lines <= 124')

def html_entity(p):
    return re.search(rb'&(?:gt|lt|amp|quot|#\d+);', p) is not None
assert not html_entity(payload) and not html_entity(NEW1 + NEW2) and b'\\le' in payload
assert html_entity(payload.replace(b'\\le', b'&lt;=', 1))
print('own guard html-entity: CLEAN; CTRL-FIRED html-entity')

assert pk.escape_survival(src3, payload) == {}
ncmd = len(re.findall(rb'\\[A-Za-z]+', payload))
for good, bad_ in ((b'\\rVert', b'\rVert'), (b'\\frac', b'\x0crac'), (b'\\Gamma', b'Gamma'), (b'\\tau', b'\tau')):
    assert good in payload
    assert pk.escape_survival(src3, payload.replace(good, b'@@', 1).replace(b'@@', bad_, 1)) != {}, good
synth = b'x \\(\\rho\\) y\n'
sp_ = pk.to_crlf_payload(synth)
assert pk.escape_survival(synth, sp_) == {} and pk.escape_survival(synth, sp_.replace(b'\\rho', b'\rho', 1)) != {}
NEWc = NEW.replace(b'\n', b'\r\n')
assert payload.count(NEWc) == 1 and NEWc.count(b'\\') == NEW.count(b'\\') == 20 and OLD.count(b'\\') == 12
assert payload.replace(NEWc, NEWc.replace(b'\\(T_n', b'(T_n', 1)).count(NEWc) == 0
def bs_ok(a, b):
    return a.count(b'\\') == b.count(b'\\') == 2 and b.replace(b'\r\n', b'\n') == a
assert bs_ok(F[1], NEW2) and not bs_ok(F[1], NEW2.replace(b'\\(W', b'(W', 1))
print('backslash survival: OK %d commands; CTRL-FIRED (\\rVert -> CR); CTRL-FIRED (\\frac -> FF); '
      'CTRL-FIRED (\\Gamma -> lost backslash); CTRL-FIRED (\\tau -> TAB); CTRL-FIRED (\\rho -> CR, synthetic); '
      'CTRL-FIRED (NEW \\(T_n lost); CTRL-FIRED (NEW2 \\(W)' % ncmd)

mid = pk.replace_once(pre, OLD1, NEW1)
mid = pk.replace_once(mid, OLD2, NEW2)
post = pk.splice_before(mid, ANCHOR, payload)
ip = post.index(P277)
seg277 = post[ip:post.index(NEWP)]
def sketched_ok(whole, seg):
    return whole.count(b'sketched') == 1 and seg.count(b'sketched') == 1 and seg.count(NEW2) == 1 \
        and NEW2.count(b'sketched') == 1 and seg.count(b'only\r\nsketched here') == 0
assert sketched_ok(post, seg277)
assert not sketched_ok(post + b' sketched', seg277)
assert not sketched_ok(post.replace(b'which is sketched', b'which is'), seg277.replace(b'which is sketched', b'which is'))
print('own guard "sketched": exactly once in the file, inside NEW2 of the item-277 paragraph: CLEAN; '
      'CTRL-FIRED (extra); CTRL-FIRED (removed)')
assert post.count(R2_WORDING) == 0 and post.count(b'For \\(T_n\\) the derivative in') == 1
assert seg277.count(b'given in the next paragraph') == 1 and seg277.count(b'next\r\nparagraph') == 1
open(D + 'appH-spliced-r3.tex', 'wb').write(post)

outs = {k: open(D + k + '_out.txt').read() for k in ('normal_model', 'fps_tail', 'klp_teeth', 'constants_cells')}
for k, o in outs.items():
    assert 'ALL PASS' in o and 'Traceback' not in o, k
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
