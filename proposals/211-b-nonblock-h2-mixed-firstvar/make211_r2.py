# -*- coding: utf-8 -*-
"""Generator for proposal 211 round 2 (built from make211_r1.py by build_make211_r2.py) (insert-only paragraph in the Problem B section).

Inserts the mixed-component / kappa_X paragraph directly after the item-207 paragraph, before the unique
two-line anchor "\\paragraph{Nearest published statements ...}" + "The nearest published analogues compute
entanglement".  Pins PRE, loads payload_src_r2.tex (LF), runs the kit guards with positive controls,
backslash-survival guards (the item-144 trap fired once while drafting: a non-raw Python string ate the
backslash of \\rho; the guard below would have caught it), splices, and writes splice-r2.txt.
Template: proposals/210-a-rank4-affinity-kappa/make210_r2.py.
"""
import contextlib, hashlib, io, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    pk.selftest()
SELFTEST_LINE = _buf.getvalue().strip()
print(SELFTEST_LINE)

BS = bytes([92]); CRLF = bytes([13, 10])
REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = 'b866cbb4acd54416dc0033e81e6f5e2d98f4e978', 1267609
HEADING = BS + b'paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}'
ANCHOR = HEADING + CRLF + b'The nearest published analogues compute entanglement'
CLOSER = b'Problem~B remains open and PROGRAMME CONDITIONAL.'

SRC_SHA1, SRC_LEN = os.environ.get('SRC_SHA1', 'PIN'), int(os.environ.get('SRC_LEN', '0'))
PINS_FILE = os.path.join(HERE, 'pins_r2.txt')
if os.path.exists(PINS_FILE):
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
assert pre[:i].endswith(b'and they say nothing about stationarity of ' + BS + b'(S_D' + BS + b'). ' + CLOSER + CRLF + CRLF), 'anchor not after the item-207 paragraph'
assert pre[max(0, i - 7000):i].count(BS + b'paragraph{Sector mixtures of the first-order') == 1, 'item-207 paragraph not directly before'
print('GUARD  two-line anchor unique at PRE line %d, directly after the item-207 paragraph' % pk.line_of(pre, i))

raw = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
assert b'\r' not in raw and all(x < 128 for x in raw) and not raw.startswith(bytes([0xEF, 0xBB, 0xBF]))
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

# backslash survival (item 144): kit multiset + explicit counts for commands starting with a Python escape letter
diff = pk.escape_survival(raw, payload)
assert not diff, diff
bad = payload.replace(BS + b'rho', bytes([13]) + b'ho', 1)
assert pk.escape_survival(raw, bad), 'escape-survival guard vacuous'
print('GUARD  escape survival identical; CTRL fires on \\rho -> CR+ho (the drafting incident)')
for cmd in (b'rho', b'bar', b'varpi', b'alpha', b'kappa', b'operatorname', b'mathsf', b'mathrm', b'frac', b'tfrac', b'ref', b'neq', b'partial', b'delta', b'omega', b'Theta', b'Sigma', b'sigma', b'emph', b'int', b'ln', b'sqrt', b'sum', b'gamma', b'Delta', b'perp', b'begin', b'end'):
    n = raw.count(BS + cmd)
    assert n > 0 and payload.count(BS + cmd) == n, (cmd, n)
for ch in (9, 7, 8, 11, 12, 13):
    assert bytes([ch]) not in raw.replace(b'\n', b''), 'control byte %d in source' % ch
assert raw.count(BS + b'rho') == 12, 'expected 12 \\rho tokens, got %d' % raw.count(BS + b'rho')
print('GUARD  backslash counts preserved for 28 commands; no control bytes; \\rho count 12')
for a, b in ((BS + b'(', BS + b')'), (BS + b'[', BS + b']')):
    assert payload.count(a) == payload.count(b)
print('GUARD  math delimiters balanced: \\( %d/%d, \\[ %d/%d' % (payload.count(BS + b'('), payload.count(BS + b')'),
                                                             payload.count(BS + b'['), payload.count(BS + b']')))

PINS = [
    (BS + b'paragraph{Mixed-component directions with', 'heading'),
    (b'and no block-diagonal path is used', 'no-block-path'),
    (b'closed or not and with or without', 'X-universal'),
    (b'This datum is a function of ' + BS + b'(' + BS + b'delta a' + BS + b') alone.', 'X-delta-a'),
    (b'therefore needs mixed components', 'mixed-needed'),
    (b'are not fixed by ' + BS + b'(' + BS + b'delta a' + BS + b')', 'd-free'),
    (b'the term that vanishes at ' + BS + b'(x^1=0' + BS + b') and restores', 'x1-vanishing-term'),
    (b'=' + BS + b'Delta_' + BS + b'perp' + BS + b'delta' + BS + b'omega_{34}' + BS + b')', 'curl-d'),
    (b'The second integral in the last display therefore equals', 'curl-d-integral'),
    (BS + b'begin{aligned}', 'aligned-split'),
    (b'For constant ' + BS + b'(b' + BS + b') both extra terms vanish', 'const-b'),
    (b'enters the first-order datum along these directions', 'kappaX-enters'),
    (b'N_{' + BS + b'mathrm{tot}}-8' + BS + b'kappa_X=N_s-6', 'Ns-6'),
    (b'a quantity of the metric ' + BS + b'(G' + BS + b') and the area variation alone', 'curvature-reading'),
    (b'depend on a direction only through its rotation average', 'rotation'),
    (b'is not established as the reduced density matrix of the connection sector', 'reflection-caveat'),
    (b'They say nothing about stationarity of', 'no-stationarity'),
    (CLOSER, 'closer'),
]
for needle, label in PINS:
    assert payload.count(needle) == 1, (label, payload.count(needle))
    assert payload.replace(needle, b'', 1).count(needle) == 0
print('GUARD  content pins present exactly once (%d): %s' % (len(PINS), ', '.join(l for _, l in PINS)))
assert payload.count(b'the terms that restore') == 0, 'review-r1 Finding 1 wording still present'
assert (payload + b' the terms that restore').count(b'the terms that restore') == 1
assert payload.count(BS + b'end{aligned}') == 1 and payload.count(BS + BS + CRLF) == 1
print('GUARD  review-r1 F1: ambiguous "the terms that restore" absent (CTRL fires); one aligned split with one line break')
OVERCLAIM = [b'is derived from the matrix', b'stationarity is derived', b'Problem~B is closed', b'closes Problem',
             b'supplies the required', b'derives Assumption', b'is the area term', b'Wald entropy', b'is stationary',
             b'proves that', b'establishes the first law', b'emergent metric is']
for tok in OVERCLAIM:
    assert payload.count(tok) == 0, tok
_c = payload.replace(b'Weighted datum.', b'Weighted datum. This supplies the required term.', 1)
assert any(_c.count(t) for t in OVERCLAIM), 'overclaim guard vacuous'
print('GUARD  overclaim tokens absent (%d); CTRL fires on an injected "supplies the required"' % len(OVERCLAIM))
assert payload.count(BS + b'label{') == 0 and payload.count(BS + b'cite') == 0 and b'Status:' not in payload
assert payload.count(b'CRITICAL PATH') == 0 and payload.count(b'PROGRAMME CONDITIONAL') == 1
print('GUARD  no label, no cite, no Status:, no CRITICAL PATH; PROGRAMME CONDITIONAL only inside the closer')

cfg = pk.GuardConfig(closer=CLOSER + CRLF + CRLF, closer_token=b'Problem~B remains open', labels=pk.chapter_labels())
bg = pk.guards(payload, cfg)
assert not bg, bg
print('GUARD  kit payload guards: all pass (%d labels checked)' % len(cfg.labels))
uniq = b'a quantity of the metric'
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
assert pre.count(CLOSER) == 11 and post.count(CLOSER) == 12
print('POST   sha1 %s  %d B  (PRE + %d B); insert-only by slicing; B closer 11 -> 12' % (pk.sha1(post), len(post), len(payload)))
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
          'anchor: TWO-LINE "paragraph{Nearest published statements ...}" + "The nearest published analogues compute entanglement"; directly after the item-207 paragraph',
          'kit selftest: %s' % SELFTEST_LINE,
          'kit guards CLEAN; generator CTRLs: escape-survival (rho->CR), overclaim, label, anchor-uniqueness, blank-line-join, idempotence']
open(os.path.join(HERE, 'splice-r2.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
print('report -> splice-r2.txt; spliced -> appH-spliced-r2.tex')
