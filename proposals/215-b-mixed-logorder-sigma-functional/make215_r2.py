# -*- coding: utf-8 -*-
"""Generator for proposal 215 round 2 (insert-only paragraph in the Problem B section; payload_src_r2.tex).

Inserts the first-order logarithmic Sigma-functional paragraph directly after the item-211 paragraph, before the
unique two-line anchor "\\paragraph{Nearest published statements ...}" + "The nearest published analogues compute
entanglement".  Pins PRE, loads payload_src_r2.tex (LF), runs the kit guards with positive controls and
backslash-survival guards (TeX bytes only via bytes([92]); item-144/211 trap), splices, writes splice-r2.txt.
Round 2 adds: per-command backslash counts r1 -> r2 (pinned), replaced-wording guards (r1 phrases absent, each
with an injected positive control) and content pins for the Finding 1-4 edits.
Template: proposals/211-b-nonblock-h2-mixed-firstvar/make211_r2.py.
"""
import contextlib, hashlib, io, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    pk.selftest()
SELFTEST_LINE = _buf.getvalue().strip().splitlines()[-1]
print(SELFTEST_LINE)

BS = bytes([92]); CRLF = bytes([13, 10])
T = lambda s: s.encode('ascii').replace(b'@', BS)      # '@' stands for a TeX backslash in this file
REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = '36c529d76d2961804a2dba2e95457b0da177fa66', 1299457
HEADING = T('@paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}')
ANCHOR = HEADING + CRLF + b'The nearest published analogues compute entanglement'
CLOSER = b'Problem~B remains open and PROGRAMME CONDITIONAL.'
PINS_FILE = os.path.join(HERE, 'pins_r2.txt')
if os.path.exists(PINS_FILE) and os.environ.get('REPIN') != '1':
    kv = dict(l.split('=', 1) for l in open(PINS_FILE).read().split())
    SRC_SHA1, SRC_LEN = kv['SRC_SHA1'], int(kv['SRC_LEN'])
    INS_SHA1, INS_LEN, INS_CRLF = kv['INS_SHA1'], int(kv['INS_LEN']), int(kv['INS_CRLF'])
else:
    INS_SHA1 = None

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE    sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
assert pre.count(ANCHOR) == 1 and pre.count(HEADING) == 1
i = pre.index(ANCHOR)
assert pre[i - 4:i] == CRLF + CRLF
assert pre[:i].endswith(T('do not derive Assumption~@ref{ass:EE}. ') + CLOSER + CRLF + CRLF), 'anchor not after item 211'
assert pre[max(0, i - 11000):i].count(T('@paragraph{Mixed-component directions with')) == 1, 'item-211 paragraph not before'
print('GUARD  two-line anchor unique at PRE line %d, directly after the item-211 paragraph' % pk.line_of(pre, i))

raw = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
assert b'\r' not in raw and all(x < 128 for x in raw) and not raw.startswith(bytes([0xEF, 0xBB, 0xBF]))
assert b'@' not in raw
payload = pk.to_crlf_payload(raw)
ind = raw.rstrip(b'\n').replace(b'\n', CRLF) + CRLF + CRLF
assert ind == payload, 'independent CRLF re-derivation disagrees with the kit'
if INS_SHA1 is None:
    with open(PINS_FILE, 'w') as fh:
        fh.write('SRC_SHA1=%s\nSRC_LEN=%d\nINS_SHA1=%s\nINS_LEN=%d\nINS_CRLF=%d\n' % (
            hashlib.sha1(raw).hexdigest(), len(raw), pk.sha1(payload), len(payload), payload.count(CRLF)))
    print('PINS written to pins_r2.txt; re-run to verify against them'); sys.exit(0)
assert hashlib.sha1(raw).hexdigest() == SRC_SHA1 and len(raw) == SRC_LEN, 'source pin mismatch'
assert pk.sha1(payload) == INS_SHA1 and len(payload) == INS_LEN and payload.count(CRLF) == INS_CRLF, 'INS pin mismatch'
print('PAYLOAD source %d B (sha1 %s) -> CRLF INS %d B (sha1 %s), CRLF=%d' % (len(raw), SRC_SHA1, len(payload), INS_SHA1, INS_CRLF))
print('GUARD  independent CRLF re-derivation matches the kit payload')

# backslash survival (items 144/211): kit multiset + explicit counts for commands, incl. Python-escape letters
diff = pk.escape_survival(raw, payload)
assert not diff, diff
bad = payload.replace(BS + b'rho', bytes([13]) + b'ho', 1)
assert pk.escape_survival(raw, bad), 'escape-survival guard vacuous'
bad2 = payload.replace(BS + b'bar', bytes([8]) + b'ar', 1)
assert pk.escape_survival(raw, bad2), 'escape-survival guard vacuous (bar)'
print('GUARD  escape survival identical; CTRL fires on \\rho -> CR+ho and \\bar -> BS-char+ar (the item-211 incidents)')
COUNTS = {b'rho': 8, b'bar': 3, b'tau': 8, b'textstyle': 5, b'Delta': 8, b'mathsf': 62, b'Sigma': 33,
          b'kappa': 9, b'frac': 8, b'tfrac': 18, b'begin': 3, b'end': 3}
for cmd in (b'rho', b'bar', b'varpi', b'kappa', b'operatorname', b'mathsf', b'mathrm', b'mathcal', b'frac', b'tfrac',
            b'ref', b'neq', b'partial', b'delta', b'omega', b'Omega', b'Sigma', b'sigma', b'emph', b'int', b'sqrt',
            b'Delta', b'perp', b'parallel', b'begin', b'end', b'tau', b'textstyle', b'bigl', b'bigr', b'phi', b'psi',
            b'chi', b'nabla', b'gamma', b'pi', b'ln', b'ge', b'qquad', b'quad', b'paragraph', b'alpha'):
    n = len(re.findall(re.escape(BS + cmd) + rb'(?![A-Za-z])', raw))
    assert n > 0 and len(re.findall(re.escape(BS + cmd) + rb'(?![A-Za-z])', payload)) == n, (cmd, n)
    if cmd in COUNTS:
        assert n == COUNTS[cmd], (cmd, n, COUNTS[cmd])
for ch in (9, 7, 8, 11, 12, 13):
    assert bytes([ch]) not in raw.replace(b'\n', b''), 'control byte %d in source' % ch
print('GUARD  backslash counts preserved for 42 commands; pinned counts %s; no control bytes'
      % ', '.join('%s=%d' % (k.decode(), v) for k, v in COUNTS.items()))

r1raw = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(r1raw).hexdigest() == 'ea7143e4580a4de4dee923b2afa56d6b568dddb3' and len(r1raw) == 9108, 'r1 source pin'


def cmdcount(b):
    out = {}
    for m in re.finditer(re.escape(BS) + rb'([A-Za-z]+)', b):
        out[m.group(1)] = out.get(m.group(1), 0) + 1
    for d in (b'(', b')', b'[', b']', b','):
        out[d] = b.count(BS + d)
    return out


c1, c2 = cmdcount(r1raw), cmdcount(raw)
DELTA = {b'(': 24, b')': 24, b',': 4, b'Delta': 1, b'Omega': 1, b'Sigma': 5, b'[': 1, b']': 1, b'chi': 2, b'delta': 2,
         b'frac': 1, b'gamma': 3, b'int': 2, b'ln': 1, b'mathrm': 2, b'mathsf': 4, b'omega': 1, b'partial': 7, b'perp': 1,
         b'tau': 1, b'tfrac': 2}
got = {k: c2.get(k, 0) - c1.get(k, 0) for k in set(c1) | set(c2) if c2.get(k, 0) != c1.get(k, 0)}
assert got == DELTA, got
assert r1raw.count(BS) == 622 and raw.count(BS) == 712
_mut = raw.replace(BS + b'partial_3b', b'partial_3b', 1)
assert {k: cmdcount(_mut).get(k, 0) - c1.get(k, 0) for k in DELTA} != DELTA, 'delta guard vacuous'
print('GUARD  per-command backslash deltas r1 -> r2 match the four edits exactly (%d commands changed; total 622 -> 712); '
      'CTRL fires on a dropped backslash' % len(DELTA))
REPLACED = [b'exact arithmetic at the backgrounds stated below gives', b'(of dimension', b'through ' + BS + b'(W' + BS + b')',
            b'at eight radial backgrounds', b'The three are independent:', b'on directions whose jets span']
for tok in REPLACED:
    assert r1raw.count(tok) == 1 and raw.count(tok) == 0, tok
    assert (raw + b' ' + tok).count(tok) == 1, 'replaced-wording guard vacuous'
print('GUARD  replaced r1 wordings absent (%d; each present once in r1); CTRL fires on re-injection' % len(REPLACED))
PINS = [
    (T('@paragraph{The first-order logarithmic @(@Sigma@)-functional along mixed-component directions'), 'heading'),
    (b'Two hypotheses are added.', 'hypotheses'),
    (b'which the preceding paragraph does not establish', 'reflection-hypothesis'),
    (b'plus terms at least quadratic in the extrinsic curvature', 'extrinsic-hypothesis'),
    (T('@mathsf D[R_G]&=-16'), 'R-formula'),
    (T('@mathsf D[R_{ijij}]&=-16'), 'Rn-formula'),
    (T('@(@mathsf D[R_@Sigma]=-@Delta_@parallel(@delta a/b^2)@)'), 'RS-formula'),
    (T('@(@mathsf D[@tau_@Omega]=-@mathsf D[R_{ijij}]@)'), 'tau-formula'),
    (b'the fixed rotation of the matrix index gives the same datum', 'J-independence'),
    (T('For nonconstant @(b@) the three are independent'), 'independence'),
    (T('constant @(b@) gives @(@mathsf Y=0@), and also @(@mathsf Z=0@)'), 'constant-b'),
    (T('@(@int@chi@,@mathrm dx^3=0@) for every @(x^4@)'), 'line-integral'),
    (T('hence compact @(d_@gamma@)'), 'compact-d'),
    (T('@mathsf Y=-@frac{2}{F(0)^2}@int_@Sigma v@,@partial_3b@,@mathrm d^2x'), 'Y-v'),
    (T('exchanged if @(@partial_3b@) vanishes identically'), 'swap'),
    (T('at every point of @(@Sigma@) and on every radial block background'), 'tau-general'),
    (T('also through @(E_s@), whose datum is @(@tfrac14@mathsf D[R_G]+@tfrac14@partial_@gamma@ln b'), 'Es-carrier'),
    (T('24@pi@textstyle@int@mathsf D[@sigma_{@mathrm{per}}]&=@tfrac45N_{@mathrm{tot}}'), 'per'),
    (T('-@tfrac1{16}(6-N_s)@,@mathsf Z'), 'cmp-Z'),
    (b'a Liouville-type functional in the coordinates of the chart', 'Liouville'),
    (T('its coefficient is proportional to @(6-N_s@) for every @(n_D@)'), 'Z-6-Ns'),
    (b'have zero integrated first-order data', 'edge-zero'),
    (T('gives @(-16@mathsf A/24@pi@) and no @(@mathsf Y@)'), 'Kabat'),
    (T('only for @(N_{@mathrm{tot}}=40@kappa_X@) in the completed replica'), 'cmp-Y-zero'),
    (T('the fixed-state functional is @(-4@mathsf Y/24@pi@)'), 'fs62'),
    (T('with no term in @(@delta a@)'), 'fs62-pointwise'),
    (b'so each carries half of the d-term and their area parts cancel', 'contacts-split'),
    (T('including the one for @(@tau_@Omega@), were checked in exact symbolic arithmetic'), 'symbolic'),
    (T('second-order jets at the point of closed first-order directions with @(@delta@rho=0@), which has dimension @(56@)'), 'jet-dim'),
    (b'They do not treat the induced-action side of these data', 'no-induced'),
    (b'They do not establish fixed-volume stationarity of the tensor block', 'no-stationarity'),
    (CLOSER, 'closer'),
]
for needle, label in PINS:
    assert payload.count(needle) == 1, (label, payload.count(needle))
    assert (payload + b' ' + needle).count(needle) == 2
print('GUARD  content pins present exactly once (%d): %s' % (len(PINS), ', '.join(l for _, l in PINS)))
assert payload.count(T('@(16@mathsf A/24@pi@)')) == 0, 'drafting sign error of the Kabat contact still present'
assert (payload + T(' @(16@mathsf A/24@pi@)')).count(T('@(16@mathsf A/24@pi@)')) == 1
print('GUARD  drafting sign error "16A/24pi" for the Kabat contact absent (CTRL fires on injection)')
OVERCLAIM = [b'is derived from the matrix', b'stationarity is derived', b'Problem~B is closed', b'closes Problem',
             b'supplies the required', b'derives Assumption', b'is the area term', b'Wald entropy', b'is stationary',
             b'proves that', b'establishes the first law', b'emergent metric is', b'selects the replica',
             b'the matrix state selects']
for tok in OVERCLAIM:
    assert payload.count(tok) == 0, tok
_c = payload.replace(b'Two hypotheses are added.', b'Two hypotheses are added. This selects the replica.', 1)
assert any(_c.count(t) for t in OVERCLAIM), 'overclaim guard vacuous'
print('GUARD  overclaim tokens absent (%d); CTRL fires on an injected "selects the replica"' % len(OVERCLAIM))
assert payload.count(BS + b'label{') == 0 and payload.count(BS + b'cite') == 0 and b'Status:' not in payload
assert payload.count(b'CRITICAL PATH') == 0 and payload.count(b'PROGRAMME CONDITIONAL') == 1
print('GUARD  no label, no cite, no Status:, no CRITICAL PATH; PROGRAMME CONDITIONAL only inside the closer')

cfg = pk.GuardConfig(closer=CLOSER + CRLF + CRLF, closer_token=b'Problem~B remains open', labels=pk.chapter_labels(),
                     token_counts={BS + b'rho': 8, BS + b'bar': 3})
bg = pk.guards(payload, cfg)
assert not bg, bg
print('GUARD  kit payload guards: all pass (%d labels checked)' % len(cfg.labels))
uniq = b'Two hypotheses are added.'
bad_pay = payload.replace(uniq, uniq + BS + b'ref{ass:no-such-label}', 1)
assert 'label:ass:no-such-label' in pk.guards(bad_pay, cfg), 'label guard vacuous'
print('CTRL   label guard fires on an undefined reference')
for lab in (b'ass:dictionary', b'ass:emergent-op', b'ass:EE'):
    assert payload.count(BS + b'ref{' + lab + b'}') == 1 and lab in cfg.labels
print('GUARD  refs ass:dictionary, ass:emergent-op, ass:EE each once and defined')
pk.check_payload(payload, cfg)

for badpre, msg in ((pre + ANCHOR, 'anchor-uniqueness'), (pre[:i - 2] + pre[i:], 'blank-line-join')):
    try:
        pk.splice_before(badpre, ANCHOR, payload); raise RuntimeError(msg + ' control did not fire')
    except AssertionError:
        print('CTRL   %s control fires' % msg)
assert pre.count(payload) == 0
post = pk.splice_before(pre, ANCHOR, payload)
assert len(post) - len(pre) == len(payload) and post.count(ANCHOR) == 1
j = post.index(payload)
assert post[:j] + post[j + len(payload):] == pre, 'not insert-only'
assert pre.count(CLOSER) == 12 and post.count(CLOSER) == 13
print('POST   sha1 %s  %d B  (PRE + %d B); insert-only by slicing; B closer 12 -> 13' % (pk.sha1(post), len(post), len(payload)))
try:
    pk.splice_before(post, ANCHOR, payload); raise RuntimeError('idempotence control did not fire')
except AssertionError:
    print('CTRL   idempotence control fires on a second splice')
out = os.path.join(HERE, 'appH-spliced-r2.tex')
open(out, 'wb').write(post)
assert pk.sha1(open(out, 'rb').read()) == pk.sha1(post)
lines = pk.splice_report(pre, payload, post, ANCHOR)
lines += ['payload_src_r2.tex LF source: sha1 %s, %d B, CRLF 0' % (SRC_SHA1, SRC_LEN),
          'INS (CRLF + trailing blank CRLF): sha1 %s, %d B, CRLF %d' % (INS_SHA1, INS_LEN, INS_CRLF),
          'byte delta POST-PRE = %d = len(INS)' % (len(post) - len(pre)),
          'anchor: TWO-LINE "paragraph{Nearest published statements ...}" + "The nearest published analogues compute entanglement"; directly after the item-211 paragraph',
          'kit selftest: %s' % SELFTEST_LINE,
          'kit guards CLEAN; generator CTRLs: escape-survival (rho->CR, bar->0x08), r1->r2 backslash deltas, replaced-wording (6), overclaim, label, Kabat-sign, anchor-uniqueness, blank-line-join, idempotence']
open(os.path.join(HERE, 'splice-r2.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
print('report -> splice-r2.txt; spliced -> appH-spliced-r2.tex')
