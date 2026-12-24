r"""Proposal 278 r2 generator (run from the repository root):
    python proposals/278-b-dirac-lemmas-L-U/make_payload_r2.py
Option (B) of review-r1 finding 1, applied VERBATIM:
- every replacement text is extracted from review-r1.md (sha1 pinned) by parsing its '## Corrected snippet' section
  (five fenced blocks F0..F4, inline back-tick spans I0..I9) and inserted byte-for-byte; each OLD span is checked
  against the review's quotation of it (the one quotation with an ellipsis is checked by prefix + suffix);
- payload_src_r2.tex is rebuilt from payload_src_r1.tex by exactly these edits plus five whitespace-only line-break
  moves (space <-> LF next to inserted snippets) and must equal the file on disk byte for byte;
- drift controls: a one-byte change in the review, in a snippet or in the rebuilt source must make the checks fire;
- payload_kit guards with all positive controls, plus own guards (html-entity, backslash survival incl. synthetic
  \rho, 'sketched' exactly once in the file and only in the second item-277 replacement, quote-check);
- two in-line replacements in the item-277 paragraph, then the new paragraph before the anchor; POST recomputed
  independently by slicing.
"""
import hashlib, re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/278-b-dirac-lemmas-L-U/'
PRE_SHA, PRE_LEN = 'c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5', 1567674
REV_SHA = '0cb0ae671b97ad7848789eeab6d7a388b79dbfc6'
SRC1_SHA = 'c1b7b623f5ee00e4c375aaae5739cc70f18b40da'
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
P277 = b'\\paragraph{The Dirac relative heat trace for a curved closed boundary at the constant block, and its first'
NEWP = b'\\paragraph{The trace-norm estimates for the curved closed boundary'
OLD1 = (b'phase; the trace-norm estimates, from finite propagation speed and the local trace ideals of the resolvent, are only'
        b'\r\nsketched here.')
OLD2 = (b'constant proper-time limits; the\r\ntrace-norm estimates of the localisation and of the remainders of the Duhamel '
        b'expansion are sketched, not written out.')


def parse_review(rev):
    t = rev.decode('utf-8')
    t = t[t.index('## Corrected snippet'):]
    fences = re.findall(r'```\n(.*?)\n```', t, re.S)
    t2 = re.sub(r'```\n.*?\n```', '', t, flags=re.S)
    inl = re.findall(r'`([^`]+)`', t2, re.S)
    return [f.encode('ascii') for f in fences], inl


def build_src2(src1, F, I):
    s = src1
    def rep(s, old, new):
        assert s.count(old) == 1, old[:50]
        return s.replace(old, new, 1)
    # Insertions: I0 -> F2 ; second display ',' -> '.' ; delete I3 (with its line break)
    s = rep(s, I[0], F[2])
    s = rep(s, F[2] + b' With the gauge', F[2] + b'\nWith the gauge')
    disp_old = b"w_B(Q)w_W(Q')e^{-c(d_Q^2+d(Q,Q')^2)}" + I[2] + b'\n\\]\n' + I[3] + b' Here'
    disp_new = b"w_B(Q)w_W(Q')e^{-c(d_Q^2+d(Q,Q')^2)}" + I[1] + b'\n\\]\nHere'
    s = rep(s, disp_old, disp_new)
    # Remainders: I4 -> F3 (line break before the snippet: whitespace only)
    s = rep(s, b' ' + I[4], b'\n' + F[3])
    # ln s: OLD from the review's prefix ... suffix, -> F4
    i = s.index(I5_PRE); j = s.index(I5_SUF, i) + len(I5_SUF)
    assert s.count(I5_PRE) == 1 and s.count(I5_SUF) == 1
    s = s[:i] + F[4] + s[j:]
    s = rep(s, b'\\(O(s^{-1/2})\\). ' + F[4], b'\\(O(s^{-1/2})\\).\n' + F[4])
    # Closer: I6 -> I7 ; I8 -> I9 (line break before the snippet: whitespace only)
    s = rep(s, I[6], I[7])
    s = rep(s, b' ' + I[8], b'\n' + I[9])
    s = rep(s, I[9] + b' at\nfinite', I[9] + b'\nat finite')
    return s


rev = open(D + 'review-r1.md', 'rb').read()
assert pk.sha1(rev) == REV_SHA, 'review-r1.md drifted'
F, Iu = parse_review(rev)
assert len(F) == 5 and len(Iu) == 14
# I5 carries an ellipsis: split into prefix / suffix
pre5, suf5 = Iu[5].split('\u2026')
I5_PRE, I5_SUF = pre5.rstrip(' ').encode('ascii'), suf5.lstrip(' ').encode('ascii')
I = [x.encode('ascii') if k != 5 else None for k, x in enumerate(Iu[:10])]
print('review-r1.md sha1 %s: %d fenced snippets, %d inline spans parsed' % (REV_SHA, len(F), len(Iu)))

src1 = open(D + 'payload_src_r1.tex', 'rb').read()
assert pk.sha1(src1) == SRC1_SHA
for k in (0, 3, 4, 6, 8):
    assert src1.count(I[k]) == 1, k
assert src1.count(I5_PRE) == 1 and src1.count(I5_SUF) == 1 and src1.index(I5_PRE) < src1.index(I5_SUF)
print('OLD spans I0,I3,I4,I6,I8 and I5 prefix/suffix each exactly once in payload_src_r1.tex')

src2 = build_src2(src1, F, I)
disk = open(D + 'payload_src_r2.tex', 'rb').read()
assert src2 == disk, 'payload_src_r2.tex differs from the rebuild'
for k, f in enumerate(F[2:], 2):
    assert src2.count(f) == 1, 'F%d not verbatim in src2' % k
for k in (7, 9):
    assert src2.count(I[k]) == 1
for k in (0, 3, 4, 6, 8):
    assert src2.count(I[k]) == 0, k
assert src2.count(I5_PRE) == 0
# only whitespace-level differences besides the snippet edits: undo the snippets and compare normalised text
print('SRC2', pk.sha1(src2), len(src2), 'max line', max(len(l) for l in src2.split(b'\n')),
      '| F2,F3,F4,I7,I9 verbatim once; I0,I3,I4,I5,I6,I8 absent; rebuild == disk')

# drift controls
bad_rev = rev.replace(b'are\ngiven in the next paragraph.\n```', b'are\ngiven in the next  paragraph.\n```', 1)
assert bad_rev != rev
try:
    assert pk.sha1(bad_rev) == REV_SHA; raise SystemExit('DEAD review-sha control')
except AssertionError:
    pass
Fb, _ = parse_review(bad_rev)
assert Fb[0] != F[0]
F_bad = list(F); F_bad[3] = F[3].replace(b'only by', b'only  by')
assert build_src2(src1, F_bad, I) != disk
try:
    build_src2(src1, F, [I[0] + b'x'] + I[1:]); raise SystemExit('DEAD old-span control')
except AssertionError:
    pass
print('CTRL-FIRED review-sha drift; CTRL-FIRED snippet drift (rebuild != disk); CTRL-FIRED old-span drift')

# item-277 replacements, CRLF, from F0 / F1
NEW1 = F[0].replace(b'\n', b'\r\n')
NEW2 = F[1].replace(b'\n', b'\r\n')
assert NEW1.startswith(OLD1[:100]) and NEW2.startswith(OLD2[:60])

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)
assert pre.count(ANCHOR) == 1 and pre.count(P277) == 1
i277, ia = pre.index(P277), pre.index(ANCHOR)
assert i277 < ia and pre.rfind(b'\\paragraph{', 0, ia) == i277
for old in (OLD1, OLD2):
    assert pre.count(old) == 1 and i277 < pre.index(old) < ia, old[:40]
assert pre[i277:ia].count(b'sketched') == 2 and pre.count(b'sketched') == 2
assert pre[:ia].endswith(b'CONDITIONAL.\r\n\r\n')
print('PRE appH', PRE_SHA, len(pre), '| item-277 paragraph line', pk.line_of(pre, i277), '| anchor line', pk.line_of(pre, ia))
print('OLD1 line %d, OLD2 line %d, each exactly once inside the item-277 paragraph'
      % (pk.line_of(pre, pre.index(OLD1)), pk.line_of(pre, pre.index(OLD2))))

assert b'\r' not in src2 and src2.endswith(b'CONDITIONAL.\n')
payload = pk.to_crlf_payload(src2)
open(D + 'payload_r2_crlf.tex', 'wb').write(payload)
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

assert pk.escape_survival(src2, payload) == {}
ncmd = len(re.findall(rb'\\[A-Za-z]+', payload))
for good, bad in ((b'\\rVert', b'\rVert'), (b'\\frac', b'\x0crac'), (b'\\Gamma', b'Gamma')):
    assert good in payload
    assert pk.escape_survival(src2, payload.replace(good, b'@@', 1).replace(b'@@', bad, 1)) != {}, good
synth = b'x \\(\\rho\\) y\n'
sp_ = pk.to_crlf_payload(synth)
assert pk.escape_survival(synth, sp_) == {} and pk.escape_survival(synth, sp_.replace(b'\\rho', b'\rho', 1)) != {}
for k in (7, 9):
    assert pk.escape_survival(I[k], I[k]) == {}
def bs_ok(a, b):
    return a.count(b'\\') == b.count(b'\\') == 2 and b.replace(b'\r\n', b'\n') == a
assert bs_ok(F[1], NEW2) and not bs_ok(F[1], NEW2.replace(b'\\(W', b'(W', 1))
print('backslash survival: OK %d commands; CTRL-FIRED (\\rVert -> CR); CTRL-FIRED (\\frac -> FF); '
      'CTRL-FIRED (\\Gamma -> lost backslash); CTRL-FIRED (\\rho -> CR, synthetic); CTRL-FIRED (NEW2 \\(W)' % ncmd)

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
assert seg277.count(b'given in the next paragraph') == 1 and seg277.count(b'next\r\nparagraph') == 1
open(D + 'appH-spliced-r2.tex', 'wb').write(post)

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
