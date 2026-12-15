# -*- coding: utf-8 -*-
"""Generator for proposal 217 round 2 (insert-only paragraph in the Problem B section).

Inserts the paragraph on Dirac fields and the reflection of the slice directly after the item-216 paragraph, before the
unique two-line anchor "paragraph{Nearest published statements ...}" + "The nearest published analogues compute
entanglement".  Pins PRE, loads payload_src_r2.tex (LF), runs the kit guards with positive controls and
backslash-survival guards (TeX bytes only via bytes([92]); '@' stands for a TeX backslash in this file), splices by the
kit, recomputes POST by slicing, writes appH-spliced-r2.tex and splice-r2.txt.
Round 2 of make217_r1.py: payload_src_r2.tex (M1 snippet, M1-consistency, m1, m2), replaced-wording guards with controls.
Run: python proposals/217-b-dirac-sectors-6-2/make217_r2.py   (first run writes pins_r2.txt, second verifies)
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
T = lambda s: s.encode('ascii').replace(b'@', BS)
REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = 'a3865d5627f1a11570622a5d6f652ca6f6ad0bd4', 1317914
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
assert pre[:i].endswith(T('or derive Assumption~@ref{ass:EE}. ') + CLOSER + CRLF + CRLF), 'anchor not after item 216'
H216 = T('@paragraph{The reduced density matrix along directions that break the reflection of the slice')
assert pre[max(0, i - 12000):i].count(H216) == 1, 'item-216 paragraph not directly before'
print('GUARD  two-line anchor unique at PRE line %d, directly after the item-216 paragraph' % pk.line_of(pre, i))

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
for cmd, ctl in ((b'rho', 13), (b'bar', 8), (b'epsilon', 27), (b'gamma', 7)):
    bad = payload.replace(BS + cmd, bytes([ctl]) + cmd[1:], 1)
    assert pk.escape_survival(raw, bad), 'escape-survival guard vacuous (%s)' % cmd.decode()
print('GUARD  escape survival identical; CTRL fires on rho -> CR, bar -> 0x08, epsilon -> 0x1b, gamma -> BEL')
COUNTS = {b'gamma': 21, b'mu': 10, b'ast': 12, b'Theta': 9, b'mathcal': 6, b'pi': 6, b'delta': 6, b'rho': 7, b'nu': 4,
          b'emph': 4, b'mapsto': 4, b'sigma': 4, b'Sigma': 4, b'ref': 3, b'partial': 2, b'phi': 2, b'pm': 2,
          b'Omega': 2, b'mathsf': 2, b'ell': 2, b'epsilon': 2, b'paragraph': 1, b'bar': 1, b'Psi': 1, b'omega': 1,
          b'ge': 1, b'LUV': 1, b'mathrm': 1, b'alpha': 1, b'operatorname': 1}
for cmd, n in COUNTS.items():
    pat = re.escape(BS + cmd) + rb'(?![A-Za-z])'
    assert len(re.findall(pat, raw)) == n and len(re.findall(pat, payload)) == n, (cmd, n)
assert raw.count(BS) == 347
for ch in (9, 7, 8, 11, 12, 13, 27):
    assert bytes([ch]) not in raw.replace(b'\n', b''), 'control byte %d in source' % ch
print('GUARD  backslash counts preserved for %d commands (total 347); no control bytes' % len(COUNTS))

PINS = [
    (T('@paragraph{Dirac fields and the reflection of the slice (conditional; not closure).}'), 'heading'),
    (T('maps @(@Theta^{12}@) to @(-@Theta^{12}@)'), 'orientation'),
    (b'the Dirac part of the replicas built with', 'P-no-go'),
    (T('the reflection @(X_1@mapsto-X_1@), for every @(F@) and @(b@)'), 'unique-map'),
    (T('This pair, @(P_@ast@), is @(P@) composed with the rotation by @(@pi@)'), 'P-star'),
    (b'The doubled kernel data are therefore independent of the lift.', 'lift-indep'),
    (b'is quaternionic and fixes the real span of the Clifford products', 'antilinear'),
    (T('@(@partial_@nu(@rho@,@Theta^{@mu@nu})=0@)'), 'divergence'),
    (b'exchanges the two chiralities', '10d'),
    (T('@(@Omega_@delta=@pi(1-n)@gamma^{12}@delta_@Sigma@)'), 'Omega-delta'),
    (b'is therefore derived along these directions for every', 'H1-derived'),
    (T('the fixed-state functional @(-4@mathsf Y/24@pi@), for every value of @(@mathsf Y@)'), '(6,2)'),
    (T('defined with @(P_@ast@).'), 'rhoD-Pstar'),
    (T('The lift of @(I@) is @(@gamma_5@)'), 'I-lift'),
    (T('has no term of order @(@LUV^2@) and no logarithmic term for every @(n_D@)'), 'no-log'),
    (b'would break this count', 'count-teeth'),
    (b'They do not decide which replica is', 'selection-open'),
    (b'They do not establish fixed-volume stationarity of the tensor block', 'no-stationarity'),
    (T('Which of @(P@) and @(P_@ast@) gives the conjugate of the state prepared by @(H_-@) is not derived here;'), 'M1-not-derived'),
    (T('defining @(@rho_D@) with @(P_@ast@) assumes that this conjugation is a symmetry of the background.'), 'M1-condition'),
    (b'the two definitions give the same first-order replica data', 'M1-bosonic'),
    (T('With @(@rho_D@) defined with @(P_@ast@), the first of the two hypotheses'), 'H1-conditional'),
    (b'in each of the three recorded replicas,', 'm1-replicas'),
    (b'In the four-dimensional Clifford algebra a Dirac mass', 'm2-Cl4'),
    (CLOSER, 'closer'),
]
for needle, label in PINS:
    assert payload.count(needle) == 1, (label, payload.count(needle))
    assert (payload + b' ' + needle).count(needle) == 2
print('GUARD  content pins present exactly once (%d): %s' % (len(PINS), ', '.join(l for _, l in PINS)))

REPLACED = [b'with each of the three recorded gluings', T('With @(P_@ast@), the first'), b'. A Dirac mass, or',
            b'derived rather than chosen', b'is the conjugation', b'is uniquely the conjugat', b'forced conjugat']
for tok in REPLACED:
    assert payload.count(tok) == 0, ('replaced wording present', tok)
for tok in REPLACED:
    _c = payload.replace(b'Spinor lifts.', b'Spinor lifts. ' + tok, 1)
    assert _c.count(tok) == 1, ('replaced-wording guard vacuous', tok)
_r1 = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert sum(_r1.count(t) for t in REPLACED[:3]) == 3, 'replaced-wording guard does not fire on the r1 source'
_m1 = payload.replace(T('defining @(@rho_D@) with @(P_@ast@) assumes that this conjugation is a symmetry of the background. '), b'', 1)
assert _m1.count(b'assumes that this conjugation') == 0 and payload.count(b'assumes that this conjugation') == 1, 'M1-condition guard vacuous'
print('GUARD  replaced r1 wordings absent (%d); CTRL fires on injection and on the r1 source; M1 condition sentence present, CTRL fires on its removal' % len(REPLACED))
OVERCLAIM = [b'is derived from the matrix', b'stationarity is derived', b'Problem~B is closed', b'closes Problem',
             b'supplies the required', b'derives Assumption', b'is the area term', b'is stationary', b'proves that',
             b'emergent metric is', b'selects the replica', b'is the trace of the', b'H1', b'H2', b'item 21',
             b'proposal', b'gatekeeper']
for tok in OVERCLAIM:
    assert payload.count(tok) == 0, tok
_c = payload.replace(b'Spinor lifts.', b'Spinor lifts. This proves that', 1)
assert any(_c.count(t) for t in OVERCLAIM), 'overclaim guard vacuous'
print('GUARD  overclaim/process tokens absent (%d); CTRL fires on an injected "proves that"' % len(OVERCLAIM))
assert payload.count(BS + b'label{') == 0 and payload.count(BS + b'cite') == 0 and b'Status:' not in payload
assert payload.count(b'CRITICAL PATH') == 0 and payload.count(b'PROGRAMME CONDITIONAL') == 1
print('GUARD  no label, no cite, no Status:, no CRITICAL PATH; PROGRAMME CONDITIONAL only inside the closer')

cfg = pk.GuardConfig(closer=CLOSER + CRLF + CRLF, closer_token=b'Problem~B remains open', labels=pk.chapter_labels(),
                     token_counts={BS + b'gamma': 21, BS + b'ast': 12})
bg = pk.guards(payload, cfg)
assert not bg, bg
print('GUARD  kit payload guards: all pass (%d labels checked)' % len(cfg.labels))
bad_pay = payload.replace(b'They do not establish', BS + b'ref{ass:no-such-label} They do not establish', 1)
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
assert post == pre[:i] + payload + pre[i:], 'POST differs from the slicing recomputation'
assert pre.count(CLOSER) == 14 and post.count(CLOSER) == 15
print('POST   sha1 %s  %d B  (PRE + %d B); insert-only by slicing; B closer 14 -> 15' % (pk.sha1(post), len(post), len(payload)))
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
          'anchor: TWO-LINE "paragraph{Nearest published statements ...}" + "The nearest published analogues compute entanglement"; directly after the item-216 paragraph',
          'payload POST lines %d-%d' % (pk.line_of(post, j), pk.line_of(post, j + len(payload)) - 1),
          'kit selftest: %s' % SELFTEST_LINE,
          'kit guards CLEAN; generator CTRLs: escape-survival (rho, bar, epsilon, gamma), overclaim, replaced-wording, M1-condition, label, anchor-uniqueness, blank-line-join, idempotence']
open(os.path.join(HERE, 'splice-r2.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
print('report -> splice-r2.txt; spliced -> appH-spliced-r2.tex')
