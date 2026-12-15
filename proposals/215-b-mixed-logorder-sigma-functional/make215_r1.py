# -*- coding: utf-8 -*-
"""Generator for proposal 215 round 1 (insert-only paragraph in the Problem B section).

Inserts the first-order logarithmic Sigma-functional paragraph directly after the item-211 paragraph, before the
unique two-line anchor "\\paragraph{Nearest published statements ...}" + "The nearest published analogues compute
entanglement".  Pins PRE, loads payload_src_r1.tex (LF), runs the kit guards with positive controls and
backslash-survival guards (TeX bytes only via bytes([92]); item-144/211 trap), splices, writes splice-r1.txt.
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
PINS_FILE = os.path.join(HERE, 'pins_r1.txt')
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

raw = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert b'\r' not in raw and all(x < 128 for x in raw) and not raw.startswith(bytes([0xEF, 0xBB, 0xBF]))
assert b'@' not in raw
payload = pk.to_crlf_payload(raw)
ind = raw.rstrip(b'\n').replace(b'\n', CRLF) + CRLF + CRLF
assert ind == payload, 'independent CRLF re-derivation disagrees with the kit'
if INS_SHA1 is None:
    with open(PINS_FILE, 'w') as fh:
        fh.write('SRC_SHA1=%s\nSRC_LEN=%d\nINS_SHA1=%s\nINS_LEN=%d\nINS_CRLF=%d\n' % (
            hashlib.sha1(raw).hexdigest(), len(raw), pk.sha1(payload), len(payload), payload.count(CRLF)))
    print('PINS written to pins_r1.txt; re-run to verify against them'); sys.exit(0)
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
COUNTS = {b'rho': 8, b'bar': 3, b'tau': 7, b'textstyle': 5, b'Delta': 7, b'mathsf': 58, b'Sigma': 28,
          b'kappa': 9, b'frac': 7, b'tfrac': 16, b'begin': 3, b'end': 3}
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
    (b'The three are independent', 'independence'),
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
    (T('(of dimension @(56@))'), 'span-dim'),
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
out = os.path.join(HERE, 'appH-spliced-r1.tex')
open(out, 'wb').write(post)
assert pk.sha1(open(out, 'rb').read()) == pk.sha1(post)
lines = pk.splice_report(pre, payload, post, ANCHOR)
lines += ['payload_src_r1.tex LF source: sha1 %s, %d B, CRLF 0' % (SRC_SHA1, SRC_LEN),
          'INS (CRLF + trailing blank CRLF): sha1 %s, %d B, CRLF %d' % (INS_SHA1, INS_LEN, INS_CRLF),
          'byte delta POST-PRE = %d = len(INS)' % (len(post) - len(pre)),
          'anchor: TWO-LINE "paragraph{Nearest published statements ...}" + "The nearest published analogues compute entanglement"; directly after the item-211 paragraph',
          'kit selftest: %s' % SELFTEST_LINE,
          'kit guards CLEAN; generator CTRLs: escape-survival (rho->CR, bar->0x08), overclaim, label, Kabat-sign, anchor-uniqueness, blank-line-join, idempotence']
open(os.path.join(HERE, 'splice-r1.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
print('report -> splice-r1.txt; spliced -> appH-spliced-r1.tex')
