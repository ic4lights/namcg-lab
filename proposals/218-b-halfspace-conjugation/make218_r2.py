# -*- coding: utf-8 -*-
"""Generator for proposal 218 round 2 (insert-only paragraph in the Problem B section).

Inserts the paragraph on the conjugate of the half-space state directly after the item-217 paragraph
("Dirac fields and the reflection of the slice"), before the unique two-line anchor
"paragraph{Nearest published statements ...}" + "The nearest published analogues compute entanglement".
Pins PRE, loads payload_src_r2.tex (LF), runs the kit guards with positive controls and backslash-survival guards
(TeX bytes only via bytes([92]); '@' stands for a TeX backslash in this file), splices by the kit, recomputes POST
by slicing, writes appH-spliced-r2.tex and splice-r2.txt.
Round 2 adds replaced-wording guards (r1 wordings absent) and the two-key OS cite guard.
Run: python proposals/218-b-halfspace-conjugation/make218_r2.py   (first run writes pins_r2.txt, second verifies)
"""
import collections, contextlib, hashlib, io, os, re, sys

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
T = lambda s: s.encode('ascii').replace(b'@', BS)
REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = '30fc1acf7da877a93f1a4fdc0c39f9015a86a272', 1325185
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
assert pre[:i].endswith(T('or derive Assumption~@ref{ass:EE}. ') + CLOSER + CRLF + CRLF), 'anchor not after item 217'
H217 = T('@paragraph{Dirac fields and the reflection of the slice (conditional; not closure).}')
assert pre.count(H217) == 1 and pre[max(0, i - 9000):i].count(H217) == 1, 'item-217 paragraph not directly before'
print('GUARD  two-line anchor unique at PRE line %d, directly after the item-217 paragraph' % pk.line_of(pre, i))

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

diff = pk.escape_survival(raw, payload)
assert not diff, diff
for cmd, ctl in ((b'rho', 13), (b'bar', 8), (b'theta', 9), (b'Theta', 9)):
    bad = payload.replace(BS + cmd, bytes([ctl]) + cmd[1:], 1)
    assert pk.escape_survival(raw, bad), 'escape-survival guard vacuous (%s)' % cmd.decode()
print('GUARD  escape survival identical; CTRL fires on rho -> CR, bar -> 0x08, theta -> TAB, Theta -> TAB')
cnt = collections.Counter(re.findall(re.escape(BS) + rb'([A-Za-z]+)', raw))
COUNTS = {b'Sigma': 2, b'Theta': 28, b'bar': 26, b'ast': 14, b'P': 0, b'mu': 15, b'emph': 4, b'ref': 4, b'cite': 2, b'operatorname': 11,
          b'rho': 5, b'gamma': 7, b'Gamma': 4, b'theta': 3, b'nu': 6, b'lambda': 5, b'partial': 5, b'omega': 5, b'mathrm': 7,
          b'paragraph': 1}
for cmd, n in COUNTS.items():
    assert cnt[cmd] == n, ('count', cmd, cnt[cmd], n)
    pat = re.escape(BS + cmd) + rb'(?![A-Za-z])'
    assert len(re.findall(pat, payload)) == n, (cmd, n)
assert raw.count(BS) == payload.count(BS) == 412, raw.count(BS)
for ch in (9, 7, 8, 11, 12, 13, 27):
    assert bytes([ch]) not in raw.replace(b'\n', b''), 'control byte %d in source' % ch
print('GUARD  backslash counts preserved for %d commands (total 412); no control bytes' % len(COUNTS))

PINS = [
    (T('@paragraph{The conjugate of the half-space state and the matrix gauge transformations (conditional; not closure).}'), 'heading'),
    (b'No reflection of the slice from the matrix algebra.', 'orientation-head'),
    (T('@(@det M=1@)'), 'det-1'),
    (b'so this obstruction is four-dimensional', '2d-control'),
    (T('L(x)=c@,@Theta(x)@,@bar P@,@Theta(@bar x)^{-1},'), 'L-formula'),
    (T('gives @(N=c(x)@mathbb 1@), and then @(@mathrm dc=0@)'), 'gradient-lemma'),
    (T('@(L=c@operatorname{diag}(-1,1,1,1)@) for every @(F@) and @(b@)'), 'radial-block'),
    (b'whose ' + T('@(@Theta^{12}@)') + b' is reversed', 'P-image'),
    (b'which is not antisymmetric', 'chart-alone-image'),
    (b'the reflection of the emergent cotangent frame', 'pullback'),
    (b'does not extend to its gauge-invariant part', 'maxwell-split'),
    (b'is the spinor form of the same condition', 'dirac-same'),
    (b'one positive eigenvalue twice, so the form is positive semidefinite', 'dirac-psd'),
    (b'hence indefinite', 'dirac-other-lift'),
    (b'it is not Hermitian', 'dirac-P-lifts'),
    (b'exact at one rational point', 'fs-psd'),
    (T('Suppose that the state space of the slice is the reconstruction of~@cite{OsterwalderSchrader1973,OsterwalderSchrader1975}'), 'OS-input'),
    (b'from the Euclidean Gaussian measure of the background with a pairing', 'N3-background-measure'),
    (T('for the whole content, in the sense of the doubled integral with the fields identified across the slice used in the preceding paragraphs.'), 'N1-qualifier'),
    (T('The factorisation of the connection sector at @(@Sigma@), its edge modes and the measure of the matrix integral are not treated.'), 'N1-scope'),
    (b'it is not inherited from a reflection of the matrix integral, by the statement on the matrix algebra.', 'N4-clause'),
    (T('the positivity of~@cite{OsterwalderSchrader1973,OsterwalderSchrader1975}'), 'N2-positivity-cite'),
    (b'which contains the one stated in the paragraph on Dirac fields and fixes the choice left open there', 'M1-link'),
    (b'statements made with ' + T('@(P@)') + b' concern a different object', 'P-other-object'),
    (b'The reconstruction is an input here', 'input-scope'),
    (b'do not decide which replica is', 'selection-open'),
    (b'do not establish fixed-volume stationarity of the tensor block', 'no-stationarity'),
    (CLOSER, 'closer'),
]
for needle, label in PINS:
    assert payload.count(needle) == 1, (label, payload.count(needle))
    assert (payload + b' ' + needle).count(needle) == 2
print('GUARD  content pins present exactly once (%d): %s' % (len(PINS), ', '.join(l for _, l in PINS)))

OVERCLAIM = [b'is derived from the matrix', b'stationarity is derived', b'Problem~B is closed', b'closes Problem',
             b'supplies the required', b'derives Assumption', b'is stationary', b'proves that', b'emergent metric is',
             b'selects the replica', b'is the trace of the', b'derived rather than chosen', b'without any assumption',
             b'unconditionally', b'H1', b'H2', b'item 21', b'proposal', b'gatekeeper', b'Lorentzian signature is derived']
for tok in OVERCLAIM:
    assert payload.count(tok) == 0, tok
_c = payload.replace(b'The reconstruction is an input here', b'The reconstruction is unconditionally an input here', 1)
assert any(_c.count(t) for t in OVERCLAIM), 'overclaim guard vacuous'
print('GUARD  overclaim/process tokens absent (%d); CTRL fires on an injected "unconditionally"' % len(OVERCLAIM))
assert payload.count(BS + b'label{') == 0 and b'Status:' not in payload
assert payload.count(b'CRITICAL PATH') == 0 and payload.count(b'PROGRAMME CONDITIONAL') == 1
CITES = [b'OsterwalderSchrader1973,OsterwalderSchrader1975'] * 2
_cite = lambda p: re.findall(re.escape(BS) + rb'cite\{([^}]*)\}', p)
assert _cite(payload) == CITES
assert _cite(payload.replace(BS + b'cite{OsterwalderSchrader1973,OsterwalderSchrader1975}', BS + b'cite{OsterwalderSchrader1973}', 1)) != CITES, 'cite guard vacuous'
print('GUARD  no label, no Status:, no CRITICAL PATH; PROGRAMME CONDITIONAL only inside the closer; cites = {OsterwalderSchrader1973,OsterwalderSchrader1975} x2; CTRL fires on a one-key cite')
REPLACED = [T('for the whole content. '), T('for the whole content.') + CRLF, b'Gaussian measure with a pairing',
            T('@cite{OsterwalderSchrader1973}'), b'beyond its two-point function. The statement']
for tok in REPLACED:
    assert payload.count(tok) == 0, ('r1 wording still present', tok)
_r1 = pk.to_crlf_payload(open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read())
assert all(_r1.count(t) >= 1 for t in REPLACED[:1] + REPLACED[2:]), 'replaced-wording guard vacuous on the r1 payload'
assert payload.count(b'whole content') == 1
print('GUARD  replaced r1 wordings absent (%d); CTRL fires on the r1 payload; whole content only with the N1 qualifier' % len(REPLACED))

bib = open(os.path.join(ROOT, 'bib', 'namcg.bib'), 'rb').read()
keys = set(pk.bib_keys(bib))
for _k in ('OsterwalderSchrader1973', 'OsterwalderSchrader1975'):
    assert _k.encode() in keys or _k in keys, ('cite key not in bib', _k)
ckeys = {k if isinstance(k, bytes) else k.encode() for k in keys}
cfg = pk.GuardConfig(closer=CLOSER + CRLF + CRLF, closer_token=b'Problem~B remains open', labels=pk.chapter_labels(),
                     cite_keys=ckeys, token_counts={BS + b'Theta': 28, BS + b'ast': 14})
bg = pk.guards(payload, cfg)
assert not bg, bg
print('GUARD  kit payload guards: all pass (%d labels, %d bib keys checked)' % (len(cfg.labels), len(ckeys)))
bad_pay = payload.replace(b'The reconstruction is an input', BS + b'ref{ass:no-such-label} The reconstruction is an input', 1)
assert 'label:ass:no-such-label' in pk.guards(bad_pay, cfg), 'label guard vacuous'
print('CTRL   label guard fires on an undefined reference')
for lab in (b'ass:dictionary', b'ass:emergent-op', b'ass:EE', b'ass:lorentzian'):
    assert payload.count(BS + b'ref{' + lab + b'}') == 1 and lab in cfg.labels
print('GUARD  refs ass:dictionary, ass:emergent-op, ass:EE, ass:lorentzian each once and defined')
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
assert post == pre[:i] + payload + pre[i:], 'POST differs from the slicing recomputation'
assert pre.count(CLOSER) == 15 and post.count(CLOSER) == 16
print('POST   sha1 %s  %d B  (PRE + %d B); insert-only by slicing; B closer 15 -> 16' % (pk.sha1(post), len(post), len(payload)))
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
          'anchor: TWO-LINE "paragraph{Nearest published statements ...}" + "The nearest published analogues compute entanglement"; directly after the item-217 paragraph',
          'payload POST lines %d-%d' % (pk.line_of(post, j), pk.line_of(post, j + len(payload)) - 1),
          'kit selftest: %s' % SELFTEST_LINE,
          'kit guards CLEAN; generator CTRLs: escape-survival (rho, bar, theta, Theta), overclaim, label, two-key cite, replaced-wording, anchor-uniqueness, blank-line-join, idempotence']
open(os.path.join(HERE, 'splice-r2.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
print('report -> splice-r2.txt; spliced -> appH-spliced-r2.tex')
